# Muzhen (Jenny) Yu | Financial Research & Data Science

I’m a graduate student in Columbia University’s Quantitative Methods in the Social Sciences program. My research interests include monetary policy, financial text analysis and empirical asset pricing.

[GitHub profile](https://github.com/JennyYu04) · [Email](mailto:my2997@columbia.edu) · [LinkedIn](https://www.linkedin.com/in/muzhen-yu-49b6b7286/)

## [FOMC statements and two-year Treasury yields](projects/fomc/README.md)

**Does the wording of a Fed statement add information beyond the rate decision?** I led the yield modeling and evaluation for 134 meetings. Changes in tone reduced test mean absolute error by just 0.008 basis points in the fixed OLS model. The improvement disappeared in validation.

The study also examines futures-implied surprises and intraday yields. A [standalone Python example](projects/fomc/REPRODUCIBILITY.md#quick-start) demonstrates the chronological split, regression models and benchmark with simulated data.

[Read the study](projects/fomc/README.md) · [View Python code](projects/fomc/synthetic_ols.py) · [Replication notes](projects/fomc/REPRODUCIBILITY.md)

## [Financial research AI agent](projects/financial-agent/README.md)

**How can an analyst tell whether a reported number belongs to the right fiscal period?** I led the Agentic Backbone team and contributed to the demo, reproducibility documentation and review of the retrieval workflow. Our case study follows a question from initial routing to the filing excerpt that supports the answer.

[Explore the architecture](projects/financial-agent/README.md#system-architecture) · [Review the test results](projects/financial-agent/README.md#evaluation-and-verified-results)
## [Multi-asset allocation across market regimes](projects/multi-asset/README.md)

I compared four- and eight-regime portfolios across equities, bonds and commodities. The eight-regime backtest led by 79 basis points annualized. A separate simulation explores how trading costs can reverse a small return advantage.

[Review the backtest](projects/multi-asset/README.md) · [Run the turnover experiment](projects/multi-asset/demo.py)

## [Rural education subsidies and educational attainment](projects/education-did/README.md)

My undergraduate thesis linked policy rollout to birth cohorts in 12,016 CFPS observations. I used cohort difference-in-differences in Stata to study how the estimated gap changed when I allowed for different underlying provincial trends.

[Read the identification strategy](projects/education-did/README.md) · [Run the simulated DID example](projects/education-did/demo.py)

---

The FOMC and financial agent projects grew out of coursework at Columbia University. The allocation and education studies draw on earlier work. Public coding examples use simulated data and are labeled separately from empirical findings.
