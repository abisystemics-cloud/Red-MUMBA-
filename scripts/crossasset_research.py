"""Momentum multi-actifs (actions, indices, or, pétrole, devises) — recherche, simulation uniquement.

    python scripts/crossasset_research.py --out data/reports/xa-001 [--offline fichier.json]

Question : le momentum de prix, testé sur l'historique long des VRAIS marchés (Yahoo), tient-il
sur des actifs qui se négocient aussi sur Hyperliquid (contrats HIP-3, préfixe « xyz: ») ?
Les contrats suivent le prix du marché réel, donc l'historique du marché réel sert de substitut
pour toute règle qui ne regarde que le prix. Le funding des contrats (propre à Hyperliquid,
depuis octobre 2025) et les écarts du week-end ne sont PAS dans ce substitut.

RÈGLES FIXÉES AVANT LE PREMIER LANCEMENT (ne pas les changer après avoir vu les résultats) :
- univers : « macro » (indices, métaux, énergie, devises : pas de biais de survie), « stocks »
  (grandes actions d'aujourd'hui : BIAISÉ, car ce sont les gagnantes de la période), « all » ;
- règles : `ts` (chaque actif acheté si son rendement sur L jours > 0, vendu sinon ; poids
  ∝ 1/volatilité 60 j, exposition brute 1×) et `xs` (tiers haut acheté, tiers bas vendu, poids
  égaux, exposition brute 1×), L ∈ {21, 63, 126, 252} jours de Bourse, rééquilibrage tous les
  5 jours de Bourse. 2 × 4 × 3 univers = 24 essais, tous comptés dans le Sharpe déflaté ;
- coûts : 10 pb par unité échangée (par côté), puis ×2 ; aucun funding, aucun glissement de week-end ;
- découpage : apprentissage ≤ 2023-12-31, validation 2024-01-01 → 2026-06-30, données « propres »
  ≥ 2026-07-01 (jamais utilisées pour choisir) ;
- PORTE (la même que le laboratoire) : Sharpe apprentissage > 0 ET borne basse IC 95 % du Sharpe
  de validation > 0 ET rendement de validation > 0 à coûts ×2. Rien n'est adopté sans la porte ;
  même avec la porte, ce n'est qu'un candidat pour le suivi en simulation, jamais de l'argent réel.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ml_engine.stats import deflated_sharpe, moments, sharpe_ci  # noqa: E402

DAY = 86_400
PERIODS = 252
LOOKBACKS = (21, 63, 126, 252)
REBAL = 5
VOL_WIN = 60
COST = 0.0010                      # 10 pb par unité échangée
SPLIT = datetime(2024, 1, 1, tzinfo=timezone.utc).timestamp() // DAY
CLEAN = datetime(2026, 7, 1, tzinfo=timezone.utc).timestamp() // DAY

# nom court → symbole Yahoo
INDICES = {"SP500": "^GSPC", "NASDAQ100": "^NDX", "NIKKEI": "^N225", "DAX": "^GDAXI", "FTSE": "^FTSE", "RUSSELL2000": "^RUT"}
METALS = {"GOLD": "GC=F", "SILVER": "SI=F", "COPPER": "HG=F", "PLATINUM": "PL=F"}
ENERGY = {"WTI": "CL=F", "BRENT": "BZ=F", "NATGAS": "NG=F"}
FX = {"EURUSD": "EURUSD=X", "USDJPY": "JPY=X", "GBPUSD": "GBPUSD=X", "AUDUSD": "AUDUSD=X", "USDCHF": "CHF=X", "USDCAD": "CAD=X"}
STOCKS = {s: s for s in ("NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "GOOGL", "META", "AMD", "NFLX", "COIN", "MSTR", "PLTR")}
CRYPTO_REF = {"BTC": "BTC-USD", "ETH": "ETH-USD"}      # référence de corrélation, jamais négociée ici
GROUPS = {"macro": {**INDICES, **METALS, **ENERGY, **FX}, "stocks": STOCKS, "all": {**INDICES, **METALS, **ENERGY, **FX, **STOCKS}}

# marchés Hyperliquid (HIP-3) possibles pour un nom court : sert à vérifier que le contrat suit le marché réel
HL_ALIASES = {"SP500": ["SP500", "US500"], "NASDAQ100": ["XYZ100", "NDX", "US100"], "GOLD": ["GOLD"], "SILVER": ["SILVER"],
              "COPPER": ["COPPER"], "WTI": ["CL", "WTI", "OIL"], "BRENT": ["BRENT"], "NATGAS": ["NATGAS"],
              "EURUSD": ["EUR"], "USDJPY": ["JPY"], **{s: [s] for s in STOCKS}}
UA = {"User-Agent": "Mozilla/5.0 (compatible; hl-swarm-research)"}


# ------------------------------------------------------------------ données
def _get_json(url: str, data: bytes | None = None, headers: dict | None = None, retries: int = 4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001 — réseau : on réessaie avec recul
            last = e
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"{url[:80]}: {last}")


def fetch_yahoo(sym: str, start: str = "2010-01-01", end: str | None = None) -> dict[int, float]:
    """→ {jour UTC (epoch/86400): clôture ajustée des splits}."""
    p1 = int(datetime.fromisoformat(start).replace(tzinfo=timezone.utc).timestamp())
    p2 = int(datetime.fromisoformat(end).replace(tzinfo=timezone.utc).timestamp()) if end else int(time.time())
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d&events=history"
    res = _get_json(url)["chart"]["result"][0]
    out: dict[int, float] = {}
    for ts, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"], strict=False):
        if c is not None and c > 0:
            out[int(ts // DAY)] = float(c)
    return out


def fetch_hl_checks(yahoo: dict[str, dict[int, float]]) -> dict:
    """Marchés HIP-3 existants, et suivi du prix réel par le contrat (corrélation des rendements journaliers)."""
    url = "https://api.hyperliquid.xyz/info"
    post = lambda body: _get_json(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})  # noqa: E731
    res: dict = {"listed": {}, "tracking": {}}
    try:
        dexs = post({"type": "perpDexs"})
        res["dexs"] = [d["name"] for d in dexs if d] if isinstance(dexs, list) else []
    except RuntimeError as e:
        res["error"] = str(e)
        return res
    names: dict[str, str] = {}
    for dex in res["dexs"]:
        try:
            for u in post({"type": "meta", "dex": dex})["universe"]:
                names[u["name"].split(":")[-1].upper()] = u["name"]
        except RuntimeError:
            continue
    res["listed"] = sorted(names.values())
    now = int(time.time() * 1000)
    for short, stems in HL_ALIASES.items():
        hit = next((names[s] for s in stems if s in names), None)
        if hit is None or short not in yahoo:
            continue
        try:
            k = post({"type": "candleSnapshot", "req": {"coin": hit, "interval": "1d", "startTime": now - 400 * DAY * 1000, "endTime": now}})
        except RuntimeError:
            continue
        hl = {int(x["t"] // 1000 // DAY): float(x["c"]) for x in k}
        common = sorted(set(hl) & set(yahoo[short]))
        if len(common) < 30:
            res["tracking"][short] = {"hl_coin": hit, "overlap_days": len(common), "first_hl_day": min(hl) if hl else None}
            continue
        a = np.diff(np.log([hl[d] for d in common]))
        b = np.diff(np.log([yahoo[short][d] for d in common]))
        res["tracking"][short] = {"hl_coin": hit, "overlap_days": len(common), "return_corr": round(float(np.corrcoef(a, b)[0, 1]), 3),
                                  "first_hl_day": min(hl), "hl_history_days": len(hl)}
    return res


# ------------------------------------------------------------------ panel
def build_panel(series: dict[str, dict[int, float]], names: list[str], min_cover: float = 0.6, ffill: int = 3) -> dict:
    """Calendrier = jours où au moins `min_cover` des actifs ont une clôture ; trous ≤ `ffill` jours comblés."""
    days_all = sorted({d for n in names for d in series[n]})
    day_idx = {d: i for i, d in enumerate(days_all)}
    M = np.full((len(days_all), len(names)), np.nan)
    for j, n in enumerate(names):
        for d, c in series[n].items():
            M[day_idx[d], j] = c
    keep = np.isfinite(M).mean(axis=1) >= min_cover
    days, M = np.asarray(days_all)[keep], M[keep]
    for j in range(M.shape[1]):
        last, age = np.nan, 0
        for t in range(M.shape[0]):
            if np.isfinite(M[t, j]):
                last, age = M[t, j], 0
            elif np.isfinite(last) and age < ffill:
                M[t, j], age = last, age + 1
    R = np.full(M.shape, np.nan)
    R[1:] = M[1:] / M[:-1] - 1
    return {"names": names, "days": days.astype(float), "C": M, "R": R}


# ------------------------------------------------------------------ règles
def weights(panel: dict, family: str, L: int) -> np.ndarray:
    """Poids cibles (T×N) ; la ligne t n'utilise que les clôtures ≤ t. Exposition brute 1×."""
    C, R = panel["C"], panel["R"]
    T, N = C.shape
    W = np.zeros((T, N))
    cur = np.zeros(N)
    for t in range(T):
        if t % REBAL == 0 and t > max(L, VOL_WIN):
            sig = C[t] / C[t - L] - 1
            ok = np.isfinite(sig)
            cur = np.zeros(N)
            if family == "ts":
                vol = np.nanstd(R[t - VOL_WIN + 1:t + 1], axis=0)
                ok &= np.isfinite(vol) & (vol > 0)
                if ok.sum() >= 3:
                    w = np.where(ok, np.sign(np.nan_to_num(sig)) / np.where(vol > 0, vol, np.nan), 0.0)
                    w = np.nan_to_num(w)
                    cur = w / np.abs(w).sum() if np.abs(w).sum() > 0 else cur
            elif family == "xs" and ok.sum() >= 6:
                idx = np.flatnonzero(ok)
                order = idx[np.argsort(sig[idx], kind="stable")]
                k = max(2, len(idx) // 3)
                cur[order[-k:]] = 0.5 / k
                cur[order[:k]] = -0.5 / k
        W[t] = cur
    return W


def backtest(W: np.ndarray, R: np.ndarray, cost: float) -> tuple[np.ndarray, np.ndarray]:
    """→ (pnl[t] gagné le jour t avec les poids de t−1, turnover[t])."""
    dW = np.abs(np.diff(W, axis=0, prepend=np.zeros((1, W.shape[1]))))
    pnl = np.zeros(W.shape[0])
    pnl[1:] = (W[:-1] * np.nan_to_num(R[1:])).sum(axis=1) - cost * dW[:-1].sum(axis=1)
    return pnl, dW.sum(axis=1)


def stats(pnl: np.ndarray) -> dict:
    if len(pnl) < 30 or pnl.std(ddof=1) <= 0:
        return {"sharpe": 0.0, "return_pct": 0.0, "max_dd_pct": 0.0, "days": int(len(pnl))}
    eq = np.cumprod(1 + pnl)
    dd = 1 - eq / np.maximum.accumulate(eq)
    return {"sharpe": round(float(pnl.mean() / pnl.std(ddof=1) * math.sqrt(PERIODS)), 2), "return_pct": round(float(eq[-1] - 1) * 100, 1),
            "max_dd_pct": round(float(dd.max()) * 100, 1), "days": int(len(pnl))}


def evaluate(panels: dict[str, dict], refs: dict[str, dict[int, float]]) -> dict:
    series, rows = {}, {}
    for gname, panel in panels.items():
        days, R = panel["days"], panel["R"]
        pre, post, clean = days < SPLIT, (days >= SPLIT) & (days < CLEAN), days >= CLEAN
        for fam in ("ts", "xs"):
            for L in LOOKBACKS:
                name = f"{gname}:{fam}{L}"
                W = weights(panel, fam, L)
                pnl, turn = backtest(W, R, COST)
                pnl2, _ = backtest(W, R, 2 * COST)
                series[name] = pnl
                lo, hi = sharpe_ci(pnl[post], periods=PERIODS, n_paths=1000) if post.sum() > 60 else (0.0, 0.0)
                row = {"pre": stats(pnl[pre]), "post": stats(pnl[post]), "clean": stats(pnl[clean]),
                       "post_cost_x2_return_pct": stats(pnl2[post])["return_pct"], "post_sharpe_ci95": [round(lo, 2), round(hi, 2)],
                       "turnover_per_year": round(float(turn[post].sum() / max(post.sum(), 1) * PERIODS), 1)}
                row["gate"] = bool(row["pre"]["sharpe"] > 0 and lo > 0 and row["post_cost_x2_return_pct"] > 0)
                # corrélation avec le bitcoin (les jours communs seulement)
                cors = {}
                for ref, px in refs.items():
                    idx = [i for i, d in enumerate(days) if int(d) in px and int(d) - 1 in px and post[i]]
                    if len(idx) > 60:
                        rr = [px[int(days[i])] / px[int(days[i]) - 1] - 1 for i in idx]
                        cors[ref] = round(float(np.corrcoef(pnl[idx], rr)[0, 1]), 2)
                row["corr_with"] = cors
                rows[name] = row
    var_trials = float(np.var([moments(series[n][(panels[n.split(":")[0]]["days"] >= SPLIT) & (panels[n.split(":")[0]]["days"] < CLEAN)])[0] for n in series]))
    for n, row in rows.items():
        p = panels[n.split(":")[0]]
        post = (p["days"] >= SPLIT) & (p["days"] < CLEAN)
        row["deflated_sharpe"] = round(float(deflated_sharpe(series[n][post], len(series), var_trials)), 3)
    return {"n_trials": len(series), "rules": rows}


def summary(res: dict) -> str:
    lines = ["règle | Sharpe avant 2024 | Sharpe 2024→juin 2026 (IC95 bas) | rend. ×2 coûts | Sharpe juil.→ | Sharpe déflaté | porte"]
    for n, r in sorted(res["rules"].items(), key=lambda kv: -kv[1]["post"]["sharpe"]):
        lines.append(f"{n} | {r['pre']['sharpe']} | {r['post']['sharpe']} ({r['post_sharpe_ci95'][0]}) | {r['post_cost_x2_return_pct']} % | "
                     f"{r['clean']['sharpe']} | {r['deflated_sharpe']} | {'OUI' if r['gate'] else 'non'}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--offline", help="JSON {nom: {jour: clôture}} au lieu d'appeler Yahoo (tests)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    allsyms = {**GROUPS["all"], **CRYPTO_REF}
    series: dict[str, dict[int, float]] = {}
    missing: list[str] = []
    if a.offline:
        series = {k: {int(d): c for d, c in v.items()} for k, v in json.loads(Path(a.offline).read_text()).items()}
    else:
        for short, sym in allsyms.items():
            try:
                series[short] = fetch_yahoo(sym)
            except RuntimeError as e:
                missing.append(f"{short}: {e}")
            time.sleep(0.5)
    coverage = {n: {"first": datetime.fromtimestamp(min(s) * DAY, timezone.utc).strftime("%Y-%m-%d"), "n": len(s)} for n, s in series.items() if s}
    panels = {}
    for g, mp in GROUPS.items():
        names = [n for n in mp if n in series and len(series[n]) > 400]
        if len(names) >= 6:
            panels[g] = build_panel(series, names)
    refs = {k: series[k] for k in CRYPTO_REF if k in series}
    res = evaluate(panels, refs) if panels else {"n_trials": 0, "rules": {}}
    res["coverage"], res["missing"], res["groups"] = coverage, missing, {g: p["names"] for g, p in panels.items()}
    if not a.offline:
        try:
            res["hyperliquid"] = fetch_hl_checks(series)
        except RuntimeError as e:
            res["hyperliquid"] = {"error": str(e)}
    (out / "crossasset.json").write_text(json.dumps(res, indent=1, default=str))
    text = summary(res)
    (out / "crossasset.txt").write_text(text + "\n")
    print(text)
    print(json.dumps({"groups": res["groups"], "missing": missing, "hyperliquid": res.get("hyperliquid", {})}, indent=1, default=str)[:6000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
