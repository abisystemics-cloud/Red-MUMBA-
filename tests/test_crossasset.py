import numpy as np

from scripts import crossasset_research as xa

DAY = 86_400


def _series(n=14, years=8, seed=1):
    rng = np.random.default_rng(seed)
    start = int(np.datetime64("2019-01-01").astype("datetime64[s]").astype(int) // DAY)
    days = [d for d in range(start, start + int(365.25 * years)) if (d + 3) % 7 < 5]        # jours ouvrés
    out = {}
    for j in range(n):
        r = rng.normal(0.0003, 0.012, len(days))
        px = 100 * np.exp(np.cumsum(r))
        out[f"A{j}"] = {d: float(p) for d, p in zip(days, px, strict=True)}
    return out


def test_weights_gross_one_and_no_lookahead():
    s = _series()
    p = xa.build_panel(s, list(s))
    for fam in ("ts", "xs"):
        W = xa.weights(p, fam, 63)
        g = np.abs(W).sum(axis=1)
        assert g.max() <= 1 + 1e-9 and g[-1] > 0.99
        if fam == "xs":
            assert abs(W[-1].sum()) < 1e-9                       # long/short : net nul
        q = {**p, "C": p["C"].copy(), "R": p["R"].copy()}
        q["C"][1500:] *= 1.7
        q["R"][1500:] = np.nan
        assert np.allclose(W[:1500], xa.weights(q, fam, 63)[:1500])


def test_backtest_costs_and_lag():
    R = np.array([[np.nan], [0.10], [0.10], [0.10]])
    W = np.array([[1.0], [1.0], [1.0], [1.0]])
    pnl, turn = xa.backtest(W, R, 0.001)
    assert pnl[0] == 0 and abs(pnl[1] - (0.10 - 0.001)) < 1e-12 and abs(pnl[2] - 0.10) < 1e-12 and turn[0] == 1


def test_evaluate_runs_and_counts_all_trials():
    s = _series()
    p = xa.build_panel(s, list(s))
    res = xa.evaluate({"macro": p}, {})
    assert res["n_trials"] == 8 and all(0 <= r["deflated_sharpe"] <= 1 for r in res["rules"].values())
    assert "règle" in xa.summary(res)
