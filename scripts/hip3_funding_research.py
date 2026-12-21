"""Funding « carry » sur les contrats HIP-3 d'Hyperliquid (actions, indices, matières premières, devises) — simulation uniquement.

    python scripts/hip3_funding_research.py --out data/reports/hip3-001 [--offline fichier.npz]

Question : la règle du champion du laboratoire (long les funding les plus bas, short les plus hauts) marche-t-elle
sur les marchés construits par des tiers (HIP-3), où le funding est calculé autrement que sur les cryptos d'origine ?
L'historique ne dépasse pas ~1 an : c'est un test d'indice, pas une preuve. Les cryptos d'origine (les 30 marchés du
laboratoire) servent de TÉMOIN sur exactement la même fenêtre.

RÈGLES FIXÉES AVANT LE PREMIER LANCEMENT :
- fenêtre : les 240 derniers jours clos ; marchés HIP-3 non retirés avec au moins 60 jours de clôtures dans la fenêtre ;
- règle : signal = − moyenne du funding journalier sur n jours (funding bas = bon) ; tiers haut acheté, tiers bas vendu,
  poids égaux, exposition brute 1× ; n ∈ {3, 7}, détention 1 ou 7 jours : 4 essais par univers, 8 en tout (comptés
  dans le Sharpe déflaté) ; au moins 8 marchés valides le jour du rééquilibrage ;
- coûts : 10 pb par unité échangée, puis ×2 ; le funding est reçu/payé (long paie un funding positif, short le reçoit) ;
- pas de découpage apprentissage/validation (trop court) : on exige que les DEUX MOITIÉS de la fenêtre soient
  positives (Sharpe > 0) ET la borne basse IC 95 % du Sharpe sur toute la fenêtre > 0 ET rendement > 0 à coûts ×2 ;
- tout résultat positif reste un candidat pour le suivi en simulation, jamais de l'argent réel.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab import hl_data  # noqa: E402
from ml_engine.stats import deflated_sharpe, moments, sharpe_ci  # noqa: E402

PERIODS = 365
WINDOW = 240
MIN_DAYS = 60
MIN_VALID = 8
COST = 0.0010
RULES = [(n, h) for n in (3, 7) for h in (1, 7)]
NATIVE = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "AVAX", "LINK", "LTC", "DOT", "ATOM", "NEAR", "APT", "ARB", "OP", "SUI",
          "INJ", "TIA", "SEI", "AAVE", "UNI", "FIL", "BCH", "ETC", "XLM", "TRX", "HBAR", "ICP", "RUNE"]


def list_hip3() -> list[str]:
    out = []
    for d in hl_data.hl_post({"type": "perpDexs"}):
        if not d:
            continue
        try:
            meta = hl_data.hl_post({"type": "meta", "dex": d["name"]})
        except RuntimeError:
            continue
        out += [u["name"] for u in meta["universe"] if not u.get("isDelisted")]
        time.sleep(0.5)
    return out


def carry_weights(C: np.ndarray, F: np.ndarray, n: int, hold: int) -> np.ndarray:
    T, N = C.shape
    sig = np.full((T, N), np.nan)
    for t in range(n - 1, T):
        w = F[t - n + 1:t + 1]
        ok = np.isfinite(C[t]) & np.isfinite(C[t - n + 1:t + 1]).all(axis=0)
        sig[t, ok] = -w[:, ok].mean(axis=0)
    W = np.zeros((T, N))
    cur = np.zeros(N)
    for t in range(T):
        if t % hold == 0:
            cur = np.zeros(N)
            ok = np.flatnonzero(np.isfinite(sig[t]))
            if len(ok) >= MIN_VALID:
                k = max(2, len(ok) // 3)
                order = ok[np.argsort(sig[t, ok], kind="stable")]
                cur[order[-k:]] = 0.5 / k
                cur[order[:k]] = -0.5 / k
        W[t] = cur
    return W


def backtest(W: np.ndarray, R: np.ndarray, F: np.ndarray, cost: float) -> np.ndarray:
    r = np.nan_to_num(R) - np.nan_to_num(F)
    dW = np.abs(np.diff(W, axis=0, prepend=np.zeros((1, W.shape[1]))))
    pnl = np.zeros(W.shape[0])
    pnl[1:] = (W[:-1] * r[1:]).sum(axis=1) - cost * dW[:-1].sum(axis=1)
    return pnl


def stats(pnl: np.ndarray) -> dict:
    if len(pnl) < 20 or pnl.std(ddof=1) <= 0:
        return {"sharpe": 0.0, "return_pct": 0.0, "max_dd_pct": 0.0, "days": int(len(pnl))}
    eq = np.cumprod(1 + pnl)
    dd = 1 - eq / np.maximum.accumulate(eq)
    return {"sharpe": round(float(pnl.mean() / pnl.std(ddof=1) * math.sqrt(PERIODS)), 2), "return_pct": round(float(eq[-1] - 1) * 100, 1),
            "max_dd_pct": round(float(dd.max()) * 100, 1), "days": int(len(pnl))}


def evaluate(panels: dict[str, dict]) -> dict:
    rows, series, spans = {}, {}, {}
    for g, p in panels.items():
        C, F, R = p["C"], p["F"], p["R"]
        valid = np.isfinite(C).sum(axis=1) >= MIN_VALID
        first = int(np.argmax(valid)) if valid.any() else 0
        spans[g] = {"first_day_index": first, "markets_used": int(np.isfinite(C).any(axis=0).sum()),
                    "markets_with_funding": int((np.abs(np.nan_to_num(F)).sum(axis=0) > 0).sum())}
        for n, h in RULES:
            W = carry_weights(C, F, n, h)
            pnl, pnl2 = backtest(W, R, F, COST), backtest(W, R, F, 2 * COST)
            sl = slice(first + n + 1, None)
            body, body2 = pnl[sl], pnl2[sl]
            half = len(body) // 2
            lo, hi = sharpe_ci(body, periods=PERIODS, n_paths=1000) if len(body) > 60 else (0.0, 0.0)
            name = f"{g}:carry{n}_hold{h}"
            series[name] = body
            row = {"all": stats(body), "first_half": stats(body[:half]), "second_half": stats(body[half:]), "ret_x2_pct": stats(body2)["return_pct"],
                   "sharpe_ci95": [round(lo, 2), round(hi, 2)]}
            row["gate"] = bool(row["first_half"]["sharpe"] > 0 and row["second_half"]["sharpe"] > 0 and lo > 0 and row["ret_x2_pct"] > 0)
            rows[name] = row
    var_trials = float(np.var([moments(s)[0] for s in series.values()]))
    for n, row in rows.items():
        row["deflated_sharpe"] = round(float(deflated_sharpe(series[n], len(series), var_trials)), 3)
    return {"n_trials": len(series), "rules": rows, "spans": spans}


def summary(res: dict) -> str:
    lines = [f"{g}: {s['markets_used']} marchés, funding trouvé pour {s['markets_with_funding']}" for g, s in res["spans"].items()]
    lines.append("règle | Sharpe fenêtre (IC95 bas) | rend. | rend. ×2 coûts | Sharpe 1re moitié | Sharpe 2e moitié | DD | Sharpe déflaté | porte")
    for n, r in sorted(res["rules"].items(), key=lambda kv: -kv[1]["all"]["sharpe"]):
        lines.append(f"{n} | {r['all']['sharpe']} ({r['sharpe_ci95'][0]}) | {r['all']['return_pct']} % | {r['ret_x2_pct']} % | "
                     f"{r['first_half']['sharpe']} | {r['second_half']['sharpe']} | {r['all']['max_dd_pct']} % | {r['deflated_sharpe']} | {'OUI' if r['gate'] else 'non'}")
    return "\n".join(lines)


def funding_profile(p: dict) -> dict:
    F = np.where(np.isfinite(p["C"]), p["F"], np.nan)
    ann = np.nanmean(F, axis=0) * 365 * 100
    disp = np.nanmean(np.nanstd(F, axis=1)) * 365 * 100
    return {"median_annual_funding_pct": round(float(np.nanmedian(ann)), 2), "p10": round(float(np.nanpercentile(ann, 10)), 2),
            "p90": round(float(np.nanpercentile(ann, 90)), 2), "avg_cross_section_std_annual_pct": round(float(disp), 2)}


def trim(p: dict) -> dict:
    keep = np.isfinite(p["C"]).sum(axis=0) >= MIN_DAYS
    return {"coins": [c for c, k in zip(p["coins"], keep, strict=True) if k], "C": p["C"][:, keep], "F": p["F"][:, keep], "R": p["R"][:, keep]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    hip3 = list_hip3()
    print(f"{len(hip3)} marchés HIP-3 listés ({time.time() - t0:.0f} s)", flush=True)
    ph = trim(hl_data.fetch_panel(hip3, lookback_days=WINDOW, pause_s=1.0))
    print(f"HIP-3 : {len(ph['coins'])} marchés retenus ({time.time() - t0:.0f} s)", flush=True)
    pn = trim(hl_data.fetch_panel(NATIVE, lookback_days=WINDOW, pause_s=1.0))
    print(f"témoin crypto : {len(pn['coins'])} marchés ({time.time() - t0:.0f} s)", flush=True)
    res = evaluate({"hip3": ph, "native": pn})
    res["funding_profile"] = {"hip3": funding_profile(ph), "native": funding_profile(pn)}
    res["coins"] = {"hip3": ph["coins"], "native": pn["coins"]}
    (out / "hip3_funding.json").write_text(json.dumps(res, indent=1))
    text = summary(res)
    (out / "hip3_funding.txt").write_text(text + "\n")
    print(text)
    print(json.dumps(res["funding_profile"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
