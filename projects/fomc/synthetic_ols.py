"""Demonstrate the FOMC model comparison on synthetic events only.

Run with Python 3.10+ and NumPy. All values are simulated. No network,
credentials or project data are needed. The split sizes mirror the study.
"""
import numpy as np


def simulate(seed=42):
    rng = np.random.default_rng(seed)
    rate = rng.choice([-50, -25, 0, 25, 50], size=135, p=[.05, .1, .7, .1, .05])
    tone = rng.uniform(-1, 1, size=135)
    # By construction, tone has no incremental predictive signal here.
    delta_yield = 0.2 * rate + rng.normal(0, 6, size=135)
    # A first difference requires a previous statement. Align all three models.
    return rate[1:], tone[1:], np.diff(tone), delta_yield[1:]


def compare(rate, tone, change, outcome):
    """Fit on the first 79 observations and evaluate later meetings in order."""
    if any(np.shape(v) != (134,) for v in (rate, tone, change, outcome)):
        raise ValueError("Expected four aligned arrays of 134 events.")
    train = slice(0, 79)
    splits = {"validation": slice(79, 102), "test": slice(102, 134)}
    base = np.column_stack((np.ones(len(rate)), rate))
    predictions = {"Zero change": np.zeros(len(rate))}
    for label, x in [
        ("Rate", base),
        ("Rate + tone", np.column_stack((base, tone))),
        ("Rate + tone change", np.column_stack((base, change))),
    ]:
        beta = np.linalg.lstsq(x[train], outcome[train], rcond=None)[0]
        predictions[label] = x @ beta

    scores = {}
    for split, ix in splits.items():
        for model, fitted in predictions.items():
            error = outcome[ix] - fitted[ix]
            scores[split, model] = (np.mean(np.abs(error)), np.sqrt(np.mean(error**2)))
    return scores


if __name__ == "__main__":
    print("Synthetic data only | errors in basis points")
    print(f"{'Split':12} {'Model':20} {'MAE':>8} {'RMSE':>8}")
    for (split, model), (mae, rmse) in compare(*simulate()).items():
        print(f"{split:12} {model:20} {mae:8.3f} {rmse:8.3f}")
