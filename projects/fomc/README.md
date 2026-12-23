# FOMC NLP & Treasury Yield Prediction

[Portfolio home](../../README.md) · [Run the synthetic example](REPRODUCIBILITY.md#quick-start) · [Original study requirements](REPRODUCIBILITY.md#original-study)

**Research question.** Does the level or change in FOMC statement tone improve estimates of announcement-day changes in the two-year U.S. Treasury yield beyond the announced policy-rate adjustment?

**Finding.** Dictionary tone offered no consistent incremental value across the 134-meeting common sample. In daily fixed OLS, the tone-change model lowered test MAE by 0.008 bp relative to the rate-only model and raised validation MAE by 0.006 bp. A 30-minute extension using MP1 found a positive in-sample surprise–yield association, while the zero-change benchmark beat all three MP1 specifications on both test error measures.

**My role.** I led the financial modeling and evaluation of two-year yield changes. I compared the rate-only and tone-augmented specifications, checked results across estimators and benchmarks, and investigated whether the choice of policy variable and event window affected the interpretation. The study uses the team’s upstream statement collection and tone scores.

## Economic motivation

The two-year yield is sensitive to expectations about the near-term policy path. A widely expected target-rate decision can contain little new information, while the statement may change expectations for subsequent meetings. Kuttner distinguishes expected decisions from futures-implied surprises. Gürkaynak, Sack, and Swanson separate the current target and the future path of policy. Doh, Song, and Yang study tone and novelty relative to alternative statements. Those designs motivate our comparison of actual rate moves, MP1, and changes in language. Our dictionary and MP1 specification test a narrower question. [Kuttner (2001)](https://www.newyorkfed.org/research/staff_reports/sr99.html) · [Gürkaynak, Sack, and Swanson (2005), working paper](https://www.federalreserve.gov/econres/feds/do-actions-speak-louder-than-words-the-response-of-asset-prices-to-monetary-policy-actions-and-statements.htm) · [Doh, Song, and Yang (2026)](https://www.aeaweb.org/articles?id=10.1257/mac.20220312)

## Data and language features

| Input | Use |
| --- | --- |
| [Federal Reserve FOMC statements](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) | Statement text, release date, and actual announced rate adjustment for 135 scheduled meetings in 2009–2025 |
| [FRED DGS2](https://fred.stlouisfed.org/series/DGS2) and [DFEDTARU](https://fred.stlouisfed.org/series/DFEDTARU) | Release-day yield less the previous trading day's yield, in basis points. The target-range upper limit served as a cross-check on rate decisions. |
| [San Francisco Fed USMPD](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) | Statements-sheet MP1, the futures-implied surprise for the current meeting, and the UST2Y yield change from 10 minutes before to 20 minutes after release. Percentage-point changes were multiplied by 100 to obtain basis points. |

The team’s NLP design used hawkish, dovish, neutral, and mixed sentence labels and compared dictionary scoring with a supervised TF-IDF approach. Part 4 uses the selected dictionary series from the team handoff. After exclusions, including rate-decision text, the statement score is the hawkish count less the dovish count, divided by included sentences. Tone change is the difference from the previous scheduled statement. The first statement therefore drops out of the three-model comparison. Dictionary rules were revised after inspecting later-period classification errors, which makes the language assessment retrospective.

## Model design and evaluation

- **A** uses actual rate adjustment. **B** adds the tone level. **C** adds the change in tone. The zero-change benchmark predicts 0 bp at every meeting.
- The 134 common events divide into **79 training** (March 2009–December 2018), **23 validation** (2019–2021), and **32 test** (2022–2025). An earlier A/B run used 135 events and provides a numerical cross-check for the Python implementation.
- Fixed OLS and Huber robust regression fit on training only. Fixed OLS uses HC3 standard errors for coefficient inference. Expanding OLS refits before each event with strictly earlier outcomes, including earlier test-period outcomes once observed.
- Ridge standardizes using training data and selects alpha by validation MAE from 0.01, 0.1, 1, 10, and 100. Each specification selected 100. Coefficients were fitted on training only.
- MAE measures typical absolute error. RMSE places more weight on large misses. Forecast errors below are in basis points. Earlier test results had already been inspected, so the robustness and intraday results are exploratory.

## Daily results and robustness

![Daily OLS error levels and within-method changes in MAE after adding tone](figures/daily-model-comparison.png)

| Method | A MAE / RMSE | B MAE / RMSE | C MAE / RMSE |
| --- | ---: | ---: | ---: |
| Fixed OLS | 8.333 / 10.498 | 8.327 / 10.544 | 8.325 / 10.476 |
| Expanding OLS | 8.397 / 10.350 | 8.459 / 10.408 | 8.446 / 10.443 |
| Huber | 8.191 / 10.219 | 8.146 / 10.249 | 8.135 / 10.119 |
| Ridge | 8.241 / 10.283 | 8.241 / 10.325 | 8.238 / 10.277 |
| Zero change | 8.219 / 10.358 | — | — |

*Test set, 32 common events. Lower is better.*

Across all four estimators, adding tone increased both validation errors. Huber C had the lowest observed test MAE and RMSE in this comparison. Its gains over rate-only Huber were 0.056 bp in MAE and 0.100 bp in RMSE and did not carry over to validation. The test outcome’s standard deviation was 10.02 bp versus 4.92 bp in training. Several large negative yield moves contributed to the wider errors.

On the training sample, the OLS coefficient for the tone level was 3.142 bp per tone unit (HC3 95% CI −11.390 to 17.673, p = 0.668). The tone-change coefficient was −1.506 bp per unit (95% CI −24.682 to 21.669, p = 0.897). Both intervals span zero and leave substantial uncertainty about the magnitude of any association.

## Exploratory extension with MP1 and intraday yields

All 135 scheduled meetings matched the USMPD Statements sheet one-to-one by date. The same 134 events and chronological splits underpin all four comparisons. In each row, A uses the listed financial predictor, B adds the tone level, and C adds the tone change.

![Within-target intraday test RMSE for the MP1, rate-adjustment, and zero-change specifications](figures/intraday-model-comparison.png)

| Financial predictor and target | A MAE / RMSE | B MAE / RMSE | C MAE / RMSE | Zero MAE / RMSE |
| --- | ---: | ---: | ---: | ---: |
| Actual rate adjustment, daily yield | 8.333 / 10.498 | 8.327 / 10.544 | 8.325 / 10.476 | 8.219 / 10.358 |
| Actual rate adjustment, 30-minute yield | 4.349 / 5.815 | 4.352 / 5.848 | 4.348 / 5.814 | 4.436 / 5.899 |
| MP1, daily yield | 8.910 / 11.287 | 9.057 / 11.504 | 8.929 / 11.319 | 8.219 / 10.358 |
| MP1, 30-minute yield | 4.609 / 6.306 | 4.609 / 6.306 | 4.578 / 6.300 | 4.436 / 5.899 |

*Fixed OLS test errors, 32 events, in bp. Compare each model against its own outcome’s benchmark.*

For the 30-minute outcome, the MP1-only model’s training slope was 1.088 bp of yield change per bp of surprise (HC3 p < 0.001). Both are measured over the same trading window. The slope describes a contemporaneous association and cannot identify the effect of the surprise or support a pre-release forecast. Within that specification family, tone change lowered test MAE by 0.031 bp relative to MP1 alone. The zero-change benchmark still had lower test errors. A supplemental TF-IDF cosine novelty measure used a training-only vocabulary and was descriptive. Dictionary tone change was zero for 50% of the common sample.

## Market implications and next research steps

For a rates researcher, the result limits the case for using this dictionary score as a stand-alone signal. The larger test moves and MP1’s in-sample association illustrate why measuring what the market expected and when prices moved matters. Daily yield changes incorporate pre-release moves and other news. Current-statement inputs arrive during the event, and the daily design supports retrospective out-of-sample scoring. The intraday design is a narrower same-window analysis. Neither design identifies a causal language effect or tests a trading strategy.

A future study could freeze the language pipeline before collecting a fresh holdout, build features relative to pre-release expectations, and model policy-path and press-conference information explicitly. The limited sample, policy regime changes, and leverage in the intraday regressions warrant more events and inference designed for dependence across meetings.
