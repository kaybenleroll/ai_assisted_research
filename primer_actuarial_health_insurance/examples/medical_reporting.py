# sync:begin medical-reporting
import numpy as np
import pandas as pd

# The March snapshot is fixed. No later reports enter either scenario.
paid = pd.Series({"January": 5408.00, "February": 5266.80, "March": 3716.00})
approved = pd.Series({"January": 5408.00, "February": 5544.00, "March": 4116.00})
completion = pd.Series({"January": 1.00, "February": 0.95, "March": 0.80})


def unpaid(fractions, payments=paid):
    months = ["January", "February", "March"]
    for values in (payments, approved, fractions):
        if values.index.tolist() != months:
            raise ValueError("Expected January, February and March in order")
        if values.dtype.kind not in "iuf" or values.isna().any() or not np.isfinite(values).all():
            raise ValueError("Amounts and completion fractions must be finite numbers")
    if payments.lt(0).any() or payments.gt(approved).any():
        raise ValueError("Payments must be between zero and the approved benefit")
    if not fractions.between(0, 1, inclusive="right").all():
        raise ValueError("Completion must be positive and at most one")
    # Check each month before summing. One month's excess cannot offset another's gap.
    ultimate = payments / fractions
    if (ultimate < approved - 1e-8).any():
        raise ValueError("Estimated ultimate below approved benefits")
    return (ultimate - payments).sum()


# These values have distinct dates, units and purposes; do not sum them.
delay = completion.copy()
delay.loc["March"] = 0.55
register = pd.DataFrame([
    ("Renewal price", "Before 2026", (57.992 + 6) / 0.90, "per member-month"),
    ("Baseline unpaid estimate", "31 March 2026", unpaid(completion), "currency units"),
    ("Delay-scenario unpaid estimate", "31 March 2026", unpaid(delay), "currency units"),
    ("Cash need in separate stress", "1 October 2026", 11000 - 7000, "currency units"),
    ("Stipulated future-service input", "31 March 2026", 45000, "currency units"),
], columns=["item", "date", "amount", "unit"])
print(register.to_string(index=False))
# sync:end medical-reporting

# Independently reconcile reported and unseen portions; no May data are used.
assert abs(unpaid(completion) - (277.20 + 400 + 529)) < 1e-8
assert abs(unpaid(delay) - (277.20 + 400 + (3716 / 0.55 - 4116))) < 1e-8
# Work backwards from the quote to the quarterly service forecast.
premium_income = register.loc[0, "amount"] * 300
available = premium_income - 0.10 * premium_income - 1800
assert abs(available - 3 * (30.8 * 68 + 2.2 * 1684)) < 1e-8
assert register.loc[3, "amount"] == 4000


def expect_invalid(fractions, payments):
    try:
        unpaid(fractions, payments)
    except ValueError:
        return
    raise AssertionError("Invalid reporting inputs accepted")


for value in [pd.NA, np.nan, np.inf, -np.inf, -1]:
    bad_fraction = completion.astype("Float64")
    bad_fraction.loc["March"] = value
    expect_invalid(bad_fraction, paid)
    bad_payment = paid.astype("Float64")
    bad_payment.loc["March"] = value
    expect_invalid(completion, bad_payment)

for value in [0, 1.01, 1.00]:
    expect_invalid(completion.replace(0.80, value), paid)
expect_invalid(completion.replace(0.95, 1.00), paid)
assert abs(unpaid(paid / approved) - 677.20) < 1e-8
expect_invalid(completion.iloc[:2], paid)
expect_invalid(completion, paid.rename(index={"March": "February"}))
expect_invalid(completion.iloc[::-1], paid.iloc[::-1])
expect_invalid(completion, paid.astype(str))

# The service and expected payment months are known, but the days are not.
# The shortest interval pairs the latest service with the earliest payment.
# For this illustration a 29 February anniversary falls on 28 February.
timing = pd.DataFrame([
    ("Shortest", "2026-03-31", "2027-05-01"),
    ("Longest", "2026-03-01", "2027-05-31"),
    ("Across leap day", "2027-03-01", "2028-03-01"),
    ("Leap day service", "2028-02-29", "2029-02-28"),
    ("One day later", "2028-02-29", "2029-03-01"),
], columns=["case", "service", "expected_payment"])
timing["service"] = pd.to_datetime(timing.service)
timing["expected_payment"] = pd.to_datetime(timing.expected_payment)
timing["anniversary"] = timing.service + pd.DateOffset(years=1)
timing["after_anniversary"] = timing.expected_payment > timing.anniversary
print("Calendar comparison only. Contract eligibility is not assessed.")
print(timing.to_string(index=False))

# Check against calendar dates directly. A year spanning leap day has 366 days.
expected_dates = pd.to_datetime([
    "2027-03-31", "2027-03-01", "2028-03-01", "2029-02-28", "2029-02-28",
])
assert timing.anniversary.eq(expected_dates).all()
assert timing.after_anniversary.tolist() == [True, True, False, False, True]
elapsed = (timing.expected_payment - timing.service).dt.days
assert elapsed.tolist() == [365 + 31, 365 + 31 + 30 + 30, 366, 365, 366]
