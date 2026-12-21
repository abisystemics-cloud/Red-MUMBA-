import numpy as np

from scripts import hip3_funding_research as hf


def _panel(T=240, N=14, seed=5):
    rng = np.random.default_rng(seed)
    R = rng.normal(0, 0.02, (T, N))
    C = 100 * np.cumprod(1 + R, axis=0)
    R = np.vstack([np.full((1, N), np.nan), C[1:] / C[:-1] - 1])
    F = rng.normal(0.0002, 0.0004, (T, N))
    return {"coins": [f"M{j}" for j in range(N)], "C": C, "F": F, "R": R}


def test_weights_gross_one_and_no_lookahead():
    p = _panel()
    W = hf.carry_weights(p["C"], p["F"], 7, 7)
    g = np.abs(W).sum(axis=1)
    assert g.max() <= 1 + 1e-9 and abs(W[-1].sum()) < 1e-9
    F2 = p["F"].copy()
    F2[150:] += 0.05
    assert np.allclose(W[:150], hf.carry_weights(p["C"], F2, 7, 7)[:150])


def test_short_receives_positive_funding():
    R = np.zeros((4, 2))
    F = np.array([[0.0, 0.0]] + [[0.01, 0.0]] * 3)
    W = np.array([[-0.5, 0.5]] * 4)
    pnl = hf.backtest(W, R, F, 0.0)
    assert pnl[1] > 0                        # le short sur le marché à funding positif encaisse


def test_evaluate_counts_trials():
    res = hf.evaluate({"hip3": _panel(seed=1), "native": _panel(seed=2)})
    assert res["n_trials"] == 8 and "règle" in hf.summary(res)
