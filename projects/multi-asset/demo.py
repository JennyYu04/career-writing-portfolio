"""Synthetic monthly allocation experiment. Python 3.10+ and NumPy."""
import numpy as np

ASSETS = ("Equities", "Bonds", "Commodities")


def simulate(months=240, seed=17):
    rng = np.random.default_rng(seed)
    # Three stylized signals, observed at each month-end.
    signals = rng.normal(size=(months, 3))
    returns = rng.normal([.005, .002, .003], [.045, .015, .055], (months, 3))
    return returns, signals


def weights(returns, signals, states, window=12):
    """Row t is the target for month t, based only on months before t."""
    if states not in (4, 8):
        raise ValueError("Use four or eight states")
    targets = []
    for t in range(window, len(returns)):
        vol = returns[t-window:t].std(axis=0, ddof=1)
        growth, inflation, liquidity = np.where(signals[t-1] >= 0, 1, -1)
        # Illustrative tilts chosen before simulation. The four-state rule
        # ignores liquidity. Neither rule estimates expected returns.
        tilt = np.array([growth, -inflation, inflation], dtype=float)
        if states == 8:
            tilt += .5 * liquidity * np.array([1, -1, 0])
        raw = (1 + .2 * tilt) / np.maximum(vol, 1e-8)
        targets.append(raw / raw.sum())
    return np.array(targets)


def backtest(returns, targets, cost_bp):
    """Apply one-way trading costs to turnover from drifted weights."""
    held = targets[0]  # Exclude initial funding for both strategies.
    net, turnover = [], []
    for r, w in zip(returns[-len(targets):], targets):
        traded = .5 * np.abs(w - held).sum()
        gross = 1 + w @ r
        net.append((1 - traded * cost_bp / 10000) * gross - 1)
        held = w * (1 + r) / gross
        turnover.append(traded)
    wealth = np.r_[1., np.cumprod(1 + np.array(net))]
    drawdown = 1 - wealth / np.maximum.accumulate(wealth)
    return wealth[-1] ** (12 / len(net)) - 1, max(drawdown), np.mean(turnover)


if __name__ == "__main__":
    r, x = simulate()
    print("SIMULATED | states  cost(bp)  CAGR  max loss from peak  mean monthly turnover")
    for n in (4, 8):
        w = weights(r, x, n)
        assert np.allclose(w.sum(axis=1), 1) and np.all(w >= 0)
        # Removing future data must leave the first 48 decisions unchanged.
        assert np.allclose(weights(r[:60], x[:60], n), w[:48])
        for fee in (0, 10, 25):
            cagr, loss, turnover = backtest(r, w, fee)
            print(f"{n:18d} {fee:8d} {cagr:8.2%} {loss:14.2%} {turnover:18.2%}")
