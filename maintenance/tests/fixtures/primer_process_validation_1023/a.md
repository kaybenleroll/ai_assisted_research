Before using an aggregate portfolio, inspect the records that could produce one. The following separate synthetic example has three policies: P1 runs for all of leap-year 2024, P2 ends on 1 July, and P3 has no claims. P1 has two claims, including C2, reported after the first valuation. Each policy has a premium in pounds; all three premiums are assumed earned over their effective coverage. The dates and values are teaching inputs, not an extract from a real insurer.

The first rows are shown here before the code. Dates use the ISO year-month-day format and monetary amounts are pounds.

| Policy | Start | End (exclusive) | Premium |
|---|---|---|---:|
| P1 | 2024-01-01 | 2025-01-01 | 366 |
| P2 | 2024-01-01 | 2024-07-01 | 182 |
| P3 | 2024-01-01 | 2025-01-01 | 366 |

| Claim | Policy | Occurred | Reported |
|---|---|---|---|
| C1 | P1 | 2024-03-01 | 2024-03-05 |
| C2 | P1 | 2024-12-20 | 2025-01-10 |
| C3 | P2 | 2024-05-01 | 2024-05-04 |

| Claim | Date | Incremental payment | Case estimate after movement |
|---|---|---:|---:|
| C1 | 2024-03-05 | 0 | 200 |
| C1 | 2024-06-01 | 100 | 150 |
| C2 | 2025-01-10 | 0 | 300 |
| C3 | 2024-05-04 | 0 | 100 |

The claims table links each event to its policy. The movements table records incremental payments and replacement case estimates. At 31 December C2 is not yet known: C1 has £100 paid and £150 outstanding, and C3 has £100 outstanding, giving £350 incurred. At 1 February the late report adds £300, giving £650. The earlier snapshot must not include that later information. Dividing the two reported claims by 2 + 182/366 earned policy-years gives an observed frequency of about 0.801 claims per policy-year; £350 divided by two gives observed incurred severity of £175. These are immature observed amounts, not ultimate losses or a future price. The policy with no claims remains in the exposure denominator.
