"""Synthetic province-by-cohort DID. Python 3.10+ and NumPy."""
import numpy as np


def simulate(seed=31, effect=.6):
    rng = np.random.default_rng(seed)
    # 30 fictional provinces, 12 cohorts and 40 observations per cell.
    p, c, _ = np.indices((30, 12, 40)).reshape(3, -1)
    cutoff = np.repeat([5, 6, 99], 10)
    eligible = (c >= cutoff[p]).astype(float)
    baseline = np.repeat([1., .5, -.5], 10) + rng.normal(0, .2, 30)
    trend = baseline[p] * (c - 5)
    y = (3 + rng.normal(0, .4, 30)[p] + .08*c + .05*trend
         + effect*eligible + rng.normal(0, .15, (30, 12))[p, c]
         + rng.normal(size=len(p)))
    return p, c, eligible, trend, y


def fit(p, c, eligible, trend, y, adjust):
    """OLS with one omitted level per fixed effect and CR1 clustered SE."""
    province = np.eye(p.max()+1)[p, 1:]
    cohort = np.eye(c.max()+1)[c, 1:]
    x = np.column_stack((eligible, np.ones(len(y)), province, cohort))
    if adjust:
        x = np.column_stack((x, trend))
    beta, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    n, k = x.shape
    if rank != k:
        raise ValueError("Design is rank deficient")
    residual = y - x @ beta
    clusters = np.unique(p)
    scores = np.array([x[p == j].T @ residual[p == j] for j in clusters])
    g = len(clusters)
    correction = g/(g-1) * (n-1)/(n-k)
    influence = np.linalg.solve(x.T @ x, scores.T)
    se = np.sqrt(correction * np.sum(influence[0]**2))
    return beta[0], se


if __name__ == "__main__":
    print("SIMULATED | true exposure coefficient = 0.60")
    for adjust in (False, True):
        b, se = fit(*simulate(), adjust)
        null, _ = fit(*simulate(effect=0), adjust)
        assert np.isclose(b - null, .6)
        print(f"Baseline-by-cohort trend: {adjust!s:5}  estimate {b:.3f}  clustered SE {se:.3f}")
