# Rural education subsidies and educational attainment

[Research portfolio](../../README.md) · [Python example](demo.py)

**Did rural students in earlier pilot provinces reach higher levels of education?** My undergraduate thesis studied China’s “Two Exemptions and One Subsidy” policy using 12,016 observations from the 2022 China Family Panel Studies (CFPS).

## How I defined exposure

I linked province-level rollout years to birth cohorts. The design compares differences between younger and older cohorts across earlier pilot and comparison provinces. It uses retrospective information from one survey wave. The time dimension is **birth year**, rather than repeated interviews before and after the policy.

I estimated the model in Stata with province and birth-year fixed effects and standard errors clustered by province. Exposure captures eligibility under the rollout rule. Actual receipt of benefits was unobserved, so I interpret the coefficient as an intent-to-treat estimate under the identifying assumptions.

## Estimates from the thesis

| Specification | Exposure coefficient | Clustered SE |
| --- | ---: | ---: |
| Province and birth-year fixed effects | 1.428 | 0.102 |
| Add individual controls | 1.372 | 0.094 |
| Add family controls | 1.314 | 0.087 |
| Add baseline provincial characteristics interacted with cohort trends | 1.226 | 0.091 |

Source — undergraduate thesis, Table 4. All specifications use the same 12,016 observations.

The estimated gap narrowed as controls entered the model. The last two estimates differ by 0.088 points. The outcome codes highest educational attainment from 0 to 9. **A point on this ordinal scale cannot be converted directly into a year of schooling.** Adjacent categories may represent different amounts of education.

## What could change the interpretation?

The design assumes that, without early rollout, differences across birth cohorts would have followed similar paths in pilot and comparison provinces. I examined pre-exposure cohort trends, placebo assignments and sensitivity to matching. These checks cannot rule out other provincial reforms that affected the same cohorts.

The sample uses rural registration at the time of observation. If schooling affected migration or registration, the sample may omit some students who benefited. A useful extension would estimate effects on specific completion milestones and examine selection into the observed rural sample.

## Run a simulated cohort experiment

Download [demo.py](demo.py) into an empty folder. With Python 3.10 or later, run

```bash
python -m pip install numpy
python demo.py
```

The Python example generates 30 fictional provinces, 12 birth cohorts and 40 observations per cell. It deliberately gives early adopters different underlying trends. The outcome is continuous and the true exposure effect is set to **0.60**. No CFPS records are included.

| Simulated model, seed 31 | Estimate | Province-clustered SE |
| --- | ---: | ---: |
| Province and cohort fixed effects | 0.958 | 0.058 |
| Add a baseline characteristic × cohort trend | 0.606 | 0.062 |

The first model mistakes part of a pre-existing trend for a policy effect. The adjustment helps because the simulation specifies that trend correctly. This exercise demonstrates a source of bias. It cannot validate the historical estimate.

The script computes a finite-sample-adjusted cluster covariance and checks that removing the imposed effect shifts both estimates by exactly 0.60. The original Stata study requires access to the underlying survey data.
