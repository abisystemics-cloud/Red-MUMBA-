"""Indice de peur des options (DVOL de Deribit) comme signal de timing sur BTC et ETH — recherche, simulation uniquement.

    python scripts/options_research.py --out data/reports/opt-001 [--offline fichier.json]

Idée : les options disent ce que les gros acteurs paient pour se couvrir. DVOL = volatilité implicite
à 30 jours (en % annuel), historique public gratuit depuis 2021. On regarde (a) son niveau et
(b) la prime de risque de volatilité = DVOL − volatilité réalisée 30 j (ce que le marché paie en plus
que ce qui s'est passé).

RÈGLES FIXÉES AVANT LE PREMIER LANCEMENT :
- signaux : `dvol` (z-score du DVOL sur n jours) et `vrp` (z-score de DVOL − vol. réalisée 30 j), n ∈ {30, 90} ;
- sens : « peur » (acheté quand le signal > 0, contrarien) ou « calme » (acheté quand le signal < 0) ;
  2 × 2 × 2 = 8 essais, tous comptés dans le Sharpe déflaté ;
- position : par coin, 0,5 si le signal est vert, sinon 0 (liquidités) ; BTC et ETH ; décision à la clôture du
  jour J, rendement du jour J+1 ; coûts 10 pb par unité échangée, puis ×2 ; aucun funding ;
- découpage : apprentissage ≤ 2023-12-31, validation 2024-01-01 → 2026-06-30, données propres ≥ 2026-07-01 ;
- PORTE (celle du laboratoire) : Sharpe apprentissage > 0 ET borne basse IC 95 % du Sharpe de validation > 0 ET
  rendement de validation > 0 à coûts ×2 ; PLUS, parce que BTC/ETH montent en moyenne : le Sharpe de la règle doit
  aussi dépasser celui de « tout acheter et garder » (même mix 50/50) sur l'apprentissage ET sur la validation.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ml_engine.stats import deflated_sharpe, moments, sharpe_ci  # noqa: E402
from scripts.crossasset_research import CLEAN, COST, DAY, SPLIT, _get_json, backtest, fetch_yahoo  # noqa: E402

PERIODS = 365
COINS = {"BTC": "BTC-USD", "ETH": "ETH-USD"}
WINDOWS = (30, 90)


def fetch_dvol(currency: str, start: str = "2021-01-01") -> dict[int, float]:
    """→ {jour UTC (epoch/86400): clôture du DVOL}, pagination par `continuation`."""
    t0 = int(datetime.fromisoformat(start).replace(tzinfo=timezone.utc).timestamp() * 1000)
    end = int(time.time() * 1000)
    out: dict[int, float] = {}
    for _ in range(12):
        url = ("https://www.deribit.com/api/v2/public/get_volatility_index_data"
               f"?currency={currency}&start_timestamp={t0}&end_timestamp={end}&resolution=1D")
        res = _get_json(url)["result"]
        for row in res.get("data") or []:
            out[int(row[0] // 1000 // DAY)] = float(row[4])
        cont = res.get("continuation")
        if not cont or int(cont) <= t0:
            break
        end = int(cont)
    return out


def zscore(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full(len(x), np.nan)
    for t in range(n - 1, len(x)):
        w = x[t - n + 1:t + 1]
        if np.isfinite(w).all() and w.std() > 0:
            out[t] = (x[t] - w.mean()) / w.std()
    return out


def build(px: dict[int, float], dv: dict[int, float]) -> dict:
    """Jours communs consécutifs ; signaux calculés avec les seules données ≤ jour t."""
    days = sorted(d for d in px if d in dv and d - 1 in px)
    C = np.array([px[d] for d in days])
    prev = np.array([px[d - 1] for d in days])
    D = np.array([dv[d] for d in days])
    R = C / prev - 1
    lr = np.log(C / prev)
    rv = np.full(len(days), np.nan)
    for t in range(29, len(days)):
        rv[t] = lr[t - 29:t + 1].std(ddof=1) * math.sqrt(365) * 100
    sig = {}
    for n in WINDOWS:
        sig[f"dvol{n}"] = zscore(D, n)
        sig[f"vrp{n}"] = zscore(D - rv, n)
    return {"days": np.array(days, dtype=float), "R": R, "sig": sig}


def stats(pnl: np.ndarray) -> dict:
    if len(pnl) < 30 or pnl.std(ddof=1) <= 0:
        return {"sharpe": 0.0, "return_pct": 0.0, "max_dd_pct": 0.0, "days": int(len(pnl))}
    eq = np.cumprod(1 + pnl)
    dd = 1 - eq / np.maximum.accumulate(eq)
    return {"sharpe": round(float(pnl.mean() / pnl.std(ddof=1) * math.sqrt(PERIODS)), 2), "return_pct": round(float(eq[-1] - 1) * 100, 1),
            "max_dd_pct": round(float(dd.max()) * 100, 1), "days": int(len(pnl))}


def evaluate(books: dict[str, dict]) -> dict:
    """books = {coin: build(...)} ; les coins sont alignés sur leurs jours communs."""
    common = sorted(set.intersection(*[set(b["days"].astype(int)) for b in books.values()]))
    coins = list(books)
    idx = {c: np.array([int(np.flatnonzero(books[c]["days"] == d)[0]) for d in common]) for c in coins}
    days = np.array(common, dtype=float)
    R = np.column_stack([books[c]["R"][idx[c]] for c in coins])
    pre, post, clean = days < SPLIT, (days >= SPLIT) & (days < CLEAN), days >= CLEAN
    bh = np.full(R.shape, 1.0 / len(coins))
    bh_pnl, _ = backtest(bh, R, COST)
    rows, series = {}, {}
    for key in books[coins[0]]["sig"]:
        for mode in ("fear", "calm"):
            S = np.column_stack([books[c]["sig"][key][idx[c]] for c in coins])
            on = (S > 0) if mode == "fear" else (S < 0)
            W = np.where(np.isfinite(S) & on, 1.0 / len(coins), 0.0)
            pnl, turn = backtest(W, R, COST)
            pnl2, _ = backtest(W, R, 2 * COST)
            name = f"{key}:{mode}"
            series[name] = pnl
            valid = np.isfinite(S).all(axis=1)
            lo, hi = sharpe_ci(pnl[post], periods=PERIODS, n_paths=1000)
            row = {"pre": stats(pnl[pre & valid]), "post": stats(pnl[post]), "clean": stats(pnl[clean]),
                   "post_cost_x2_return_pct": stats(pnl2[post])["return_pct"], "post_sharpe_ci95": [round(lo, 2), round(hi, 2)],
                   "time_in_market_pct": round(float(W[valid].sum(axis=1).mean() / 1.0 * 100), 0),
                   "corr_with_buyhold": round(float(np.corrcoef(pnl[post], bh_pnl[post])[0, 1]), 2)}
            row["beats_buyhold"] = bool(row["pre"]["sharpe"] > stats(bh_pnl[pre & valid])["sharpe"] and row["post"]["sharpe"] > stats(bh_pnl[post])["sharpe"])
            row["gate"] = bool(row["pre"]["sharpe"] > 0 and lo > 0 and row["post_cost_x2_return_pct"] > 0 and row["beats_buyhold"])
            rows[name] = row
    var_trials = float(np.var([moments(p[post])[0] for p in series.values()]))
    for n, row in rows.items():
        row["deflated_sharpe"] = round(float(deflated_sharpe(series[n][post], len(series), var_trials)), 3)
    return {"n_trials": len(series), "rules": rows, "buyhold": {"pre": stats(bh_pnl[pre]), "post": stats(bh_pnl[post]), "clean": stats(bh_pnl[clean])},
            "days": {"first": int(days[0]), "last": int(days[-1]), "n": len(days)}}


def summary(res: dict) -> str:
    b = res["buyhold"]
    lines = [f"tout acheter et garder (50/50) : Sharpe avant 2024 {b['pre']['sharpe']} | validation {b['post']['sharpe']} | juil.→ {b['clean']['sharpe']}",
             "règle | Sharpe avant 2024 | Sharpe 2024→juin 2026 (IC95 bas) | rend. ×2 coûts | Sharpe juil.→ | % du temps investi | Sharpe déflaté | bat B&H | porte"]
    for n, r in sorted(res["rules"].items(), key=lambda kv: -kv[1]["post"]["sharpe"]):
        lines.append(f"{n} | {r['pre']['sharpe']} | {r['post']['sharpe']} ({r['post_sharpe_ci95'][0]}) | {r['post_cost_x2_return_pct']} % | "
                     f"{r['clean']['sharpe']} | {r['time_in_market_pct']} | {r['deflated_sharpe']} | {'oui' if r['beats_buyhold'] else 'non'} | {'OUI' if r['gate'] else 'non'}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--offline", help="JSON {'px': {coin: {jour: clôture}}, 'dvol': {coin: {jour: dvol}}} (tests)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.offline:
        raw = json.loads(Path(a.offline).read_text())
        px = {c: {int(d): v for d, v in m.items()} for c, m in raw["px"].items()}
        dv = {c: {int(d): v for d, v in m.items()} for c, m in raw["dvol"].items()}
    else:
        px = {c: fetch_yahoo(sym, start="2020-06-01") for c, sym in COINS.items()}
        dv = {c: fetch_dvol(c) for c in COINS}
    books = {c: build(px[c], dv[c]) for c in COINS}
    res = evaluate(books)
    res["dvol_coverage"] = {c: {"first": datetime.fromtimestamp(min(m) * DAY, timezone.utc).strftime("%Y-%m-%d"), "last": datetime.fromtimestamp(max(m) * DAY, timezone.utc).strftime("%Y-%m-%d"),
                                "last_value": round(m[max(m)], 1), "n": len(m)} for c, m in dv.items()}
    (out / "options.json").write_text(json.dumps(res, indent=1))
    text = summary(res)
    (out / "options.txt").write_text(text + "\n")
    print(text)
    print(json.dumps(res["dvol_coverage"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
