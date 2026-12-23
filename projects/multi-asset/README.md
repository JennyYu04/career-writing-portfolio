# Multi-asset allocation across market regimes

[Research portfolio](../../README.md) · [Python example](demo.py)

**Does a finer market classification improve a portfolio enough to justify more trading?** I compared four- and eight-regime allocations across equities, bonds and commodities. The backtest favored eight regimes. A separate simulation shows why turnover deserves a closer look.

## Historical comparison

I used Python to backtest an inverse-volatility allocation and compared portfolio returns and peak-to-trough losses from January 2014 through August 2025. Inverse volatility gives a smaller starting weight to assets with larger recent price fluctuations. Correlations still matter for the risk of the whole portfolio.

| Historical measure | Four regimes | Eight regimes |
| --- | ---: | ---: |
| Annualized return | 7.57% | 8.36% |
| Maximum drawdown, magnitude | 12.3% | 11.7% |

The annualized return gap was about **79 basis points**. The worst loss from a prior peak was about **0.6 percentage points smaller**. These are descriptive backtest results. The comparison alone cannot establish whether the extra regimes would add value after trading costs or on a fresh sample.

## A separate experiment with simulated returns

Download [demo.py](demo.py) into an empty folder. With Python 3.10 or later, run

```bash
python -m pip install numpy
python demo.py
```

The example uses invented rules and synthetic data. It illustrates the mechanics independently of the original strategy and contains no employer data, code or proprietary signals.

1. Estimate monthly volatility from the previous 12 months and normalize inverse-volatility weights.
2. Tilt the weights using the signs of two simulated signals for four regimes. Add a third signal for eight. Only prior observations enter each decision.
3. After each return, allow portfolio weights to drift. Charge 0, 10 or 25 basis points per unit of one-way turnover on the next rebalance.
4. Compare compound annual growth, maximum drawdown and turnover. The script checks that weights sum to one and removing future observations leaves earlier decisions unchanged.

| Simulated annual growth, seed 17 | Four regimes | Eight regimes |
| --- | ---: | ---: |
| No trading cost | 6.92% | 6.93% |
| 10 bp | 6.80% | 6.80% |
| 25 bp | 6.63% | 6.61% |

The eight-regime rule traded 9.90% of portfolio value per month on average, versus 9.04% for four regimes. Its small gross advantage reversed at 25 bp. Signals and returns are independent in this simulation, so the ranking illustrates cost sensitivity, not investment skill.

**Next test.** Freeze the rules, lag macroeconomic releases to their actual availability dates and compare net returns in rolling holdout windows against a plain inverse-volatility benchmark.
