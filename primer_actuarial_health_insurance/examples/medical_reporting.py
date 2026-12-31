# sync:begin medical-reporting
import numpy as np
import pandas as pd

# Cash and approved benefits are in currency units at 31 March. Each
# completion fraction estimates how much of that month's final cost is paid.
snapshot = pd.DataFrame(
    [
        ("January",  5408.00, 5408.00, 1.00),
        ("February", 5266.80, 5544.00, 0.95),
        ("March",    3716.00, 4116.00, 0.80),
    ],
    columns=["month", "paid", "approved", "completion"],
).set_index("month", verify_integrity=True)
paid = snapshot.paid
approved = snapshot.approved
completion = snapshot.completion


def unpaid(fractions, payments=paid):
    months = ["January", "February", "March"]
    # Require the same three service months on both sides of the calculation.
    for values in (payments, approved, fractions):
        if values.index.tolist() != months:
            raise ValueError("Expected January, February and March in order")
        if (values.dtype.kind not in "iuf" or values.isna().any()
                or not np.isfinite(values).all()):
            raise ValueError("Amounts and completion fractions must be finite numbers")

    if payments.lt(0).any() or payments.gt(approved).any():
        raise ValueError("Payments must be between zero and the approved benefit")
    if not fractions.between(0, 1, inclusive="right").all():
        raise ValueError("Completion must be positive and at most one")

    # Each estimate must cover that month's approvals before we add months.
    ultimate = payments / fractions
    if (ultimate < approved - 1e-8).any():
        raise ValueError("Estimated ultimate below approved benefits")

    # Deduct cash once. The balance includes known unpaid and unseen claims.
    return (ultimate - payments).sum()


# Keep the cash and approvals fixed. Change only March settlement speed.
delay = completion.copy()
delay.loc["March"] = 0.55
baseline_unpaid = unpaid(completion)
delay_unpaid = unpaid(delay)

# After the premium expense, 90% remains for claims and administration.
renewal_price = (57.992 + 6) / 0.90

# The insurer must fund October's claim before the recovery arrives.
cash_need = 11000 - 7000
future_service = 45000  # Stipulated for cover remaining after March.

# The entries have different dates, units and purposes. Do not total them.
register = pd.DataFrame(
    [
        ("Renewal price", "Before 2026", renewal_price, "per member-month"),
        ("Baseline unpaid estimate", "31 March 2026", baseline_unpaid, "currency units"),
        ("Delay-scenario unpaid estimate", "31 March 2026", delay_unpaid, "currency units"),
        ("Cash need in separate stress", "1 October 2026", cash_need, "currency units"),
        ("Stipulated future-service input", "31 March 2026", future_service, "currency units"),
    ],
    columns=["item", "date", "amount", "unit"],
)

print(register.to_string(index=False))
# sync:end medical-reporting

# Independently reconcile reported and unseen portions; no May data are used.
amounts = register.set_index("item", verify_integrity=True).amount
assert abs(amounts["Baseline unpaid estimate"] - (277.20 + 400 + 529)) < 1e-8
delay_unseen = 3716 / 0.55 - 4116
assert abs(amounts["Delay-scenario unpaid estimate"] - (277.20 + 400 + delay_unseen)) < 1e-8

# Work backwards from the quote to the quarterly service forecast.
premium_income = amounts["Renewal price"] * 300
available = premium_income - 0.10 * premium_income - 1800
assert abs(available - 3 * (30.8 * 68 + 2.2 * 1684)) < 1e-8
assert amounts["Cash need in separate stress"] == 4000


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

# Even 100% completion can imply a cost below approved benefits.
for value in [0, 1.01, 1.00]:
    expect_invalid(completion.replace(0.80, value), paid)
expect_invalid(completion.replace(0.95, 1.00), paid)
assert abs(unpaid(paid / approved) - 677.20) < 1e-8

# Reject dropped, duplicated or misaligned service months.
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

# Use a calendar anniversary so the interval can include a leap day.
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
