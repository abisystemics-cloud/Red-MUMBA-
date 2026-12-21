import numpy as np

from scripts import options_research as op


def _data(seed=3, years=6):
    rng = np.random.default_rng(seed)
    start = int(np.datetime64("2021-02-01").astype("datetime64[s]").astype(int) // 86_400)
    days = list(range(start, start + 365 * years))
    px, dv = {}, {}
    for c in ("BTC", "ETH"):
        r = rng.normal(0.0005, 0.03, len(days))
        p = 100 * np.exp(np.cumsum(r))
        px[c] = {d: float(v) for d, v in zip(days, p, strict=True)}
        dv[c] = {d: float(60 + 10 * np.sin(i / 20) + rng.normal(0, 3)) for i, d in enumerate(days)}
    return px, dv


def test_signals_do_not_look_ahead():
    px, dv = _data()
    b1 = op.build(px["BTC"], dv["BTC"])
    px2, dv2 = {d: v for d, v in px["BTC"].items()}, dict(dv["BTC"])
    cut = sorted(dv2)[1500]
    for d in sorted(dv2):
        if d >= cut:
            dv2[d] *= 3
            px2[d] *= 1.5
    b2 = op.build(px2, dv2)
    i = int(np.flatnonzero(b1["days"] == cut)[0]) - 1
    for k in b1["sig"]:
        assert np.allclose(b1["sig"][k][:i], b2["sig"][k][:i], equal_nan=True)


def test_evaluate_counts_trials_and_runs():
    px, dv = _data()
    res = op.evaluate({c: op.build(px[c], dv[c]) for c in ("BTC", "ETH")})
    assert res["n_trials"] == 8
    assert all(0 <= r["deflated_sharpe"] <= 1 for r in res["rules"].values())
    assert "règle" in op.summary(res)
