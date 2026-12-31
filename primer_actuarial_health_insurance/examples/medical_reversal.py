# sync:begin medical-reversal
import numpy as np
import pandas as pd

# A first instalment is paid, reversed and reissued for the same visit.
# Keep the original posting. A reversal returns cash to the insurer.
transactions = pd.DataFrame([
    ("T1", "V1", "2024-01-31", "transfer", None, 5120),
    ("T2", "V1", "2024-02-01", "reversal", "T1", -5120),
    ("T3", "V1", "2024-02-02", "reissue", "T2", 5120),
], columns=["id", "service", "posted", "kind", "linked_to", "cents"])
transactions["posted"] = pd.to_datetime(transactions.posted)


def net_cash(records, cutoff):
    # A midnight timestamp represents a whole day, including all its postings.
    if not isinstance(cutoff, pd.Timestamp) or cutoff.tz is not None:
        raise ValueError("Expected a date-only cut-off")
    if cutoff != cutoff.normalize():
        raise ValueError("Expected a date-only cut-off")

    posted = records.posted
    if not pd.api.types.is_datetime64_any_dtype(posted) or posted.dt.tz is not None:
        raise ValueError("Expected date-only postings")
    if posted.isna().any() or not posted.eq(posted.dt.normalize()).all():
        raise ValueError("Missing or invalid posting date")

    # Freeze the history first. A future correction cannot change today's cash.
    visible = records.loc[records.posted <= cutoff]
    if visible.id.isna().any() or not visible.id.is_unique:
        raise ValueError("Missing or duplicate transaction ID")
    kinds = ["transfer", "reversal", "reissue"]
    if visible.service.isna().any() or not visible.kind.isin(kinds).all():
        raise ValueError("Missing service or invalid transaction type")
    if not visible.linked_to.isna().eq(visible.kind.eq("transfer")).all():
        raise ValueError("Only transfers may omit a link")

    # Work in whole cents. Only reversals have negative cash flow here.
    cents = visible.cents
    if cents.dtype.kind not in "iuf" or cents.isna().any() or not np.isfinite(cents).all():
        raise ValueError("Expected finite amounts")
    if not cents.mod(1).eq(0).all():
        raise ValueError("Expected whole cents")
    reversal = visible.kind.eq("reversal")
    if cents.eq(0).any() or not cents.lt(0).eq(reversal).all():
        raise ValueError("Incorrect transaction sign")

    # Each correction must point to a visible, earlier posting for this service.
    corrections = visible.loc[visible.kind.ne("transfer")]
    if not corrections.linked_to.is_unique:
        raise ValueError("Repeated correction link")
    links = corrections.merge(
        visible, left_on="linked_to", right_on="id", how="left",
        suffixes=("", "_prior"), validate="one_to_one",
    )
    if links.id_prior.isna().any():
        raise ValueError("Orphan correction")

    # Reverse a transfer, then reissue against its reversal. Each pair
    # must cancel exactly and refer to the same service in date order.
    expected = links.kind.map({"reversal": "transfer", "reissue": "reversal"})
    valid = (
        links.kind_prior.eq(expected)
        & links.service.eq(links.service_prior)
        & links.posted.gt(links.posted_prior)
        & links.cents.eq(-links.cents_prior)
    )
    if not valid.all():
        raise ValueError("Inconsistent correction")

    return visible.cents.sum()


# Compare the day before payment with each day on which a posting arrives.
dates = pd.date_range("2024-01-30", "2024-02-02")
snapshots = pd.DataFrame({"as_of": dates})
snapshots["net_cents"] = [net_cash(transactions, date) for date in dates]

print(transactions.to_string(index=False))
print(snapshots.to_string(index=False))
# sync:end medical-reversal

# Deliberate error: count both positive postings but omit the reversal.
as_of = snapshots.set_index("as_of", verify_integrity=True).net_cents
transfer_day = transactions.loc[transactions.id.eq("T1"), "posted"].item()
reissue_day = transactions.loc[transactions.id.eq("T3"), "posted"].item()
posted = transactions.loc[transactions.posted.le(reissue_day)]
wrong_gross = posted.loc[posted.cents.gt(0), "cents"].sum()
reversal = posted.loc[posted.kind.eq("reversal"), "cents"].item()
correct_net = as_of.at[reissue_day]

print(f"Ignoring the reversal: {wrong_gross / 100:.2f}. Signed net: {correct_net / 100:.2f}")
assert wrong_gross + reversal == correct_net
assert wrong_gross == 2 * as_of.at[transfer_day]

# The reissue leaves one net first instalment. Add the two later instalments.
assert snapshots.net_cents.tolist() == [0, 5120, 0, 5120]
assert snapshots.net_cents.diff().dropna().tolist() == [5120, -5120, 5120]
assert correct_net + 960 + 320 == 6400


def expect_invalid(records, message, cutoff=reissue_day):
    try:
        net_cash(records, cutoff)
    except ValueError as error:
        assert message in str(error)
    else:
        raise AssertionError("Invalid history accepted")


# A missing original or a repeated ID must stop the calculation.
orphan = transactions.loc[transactions.id.ne("T1")]
original = transactions.loc[transactions.id.eq("T1")]
duplicate = pd.concat([transactions, original], ignore_index=True)
expect_invalid(orphan, "Orphan correction")
expect_invalid(duplicate, "duplicate")

# Exercise the amount and sign rules separately from the posting dates.
for amount, message in [
    (pd.NA, "finite"), (np.inf, "finite"), (-np.inf, "finite"),
    (5120.5, "whole cents"), (0, "sign"),
]:
    invalid = transactions.astype({"cents": "Float64"})
    invalid.loc[invalid.id.eq("T1"), "cents"] = amount
    expect_invalid(invalid, message)
expect_invalid(transactions.assign(cents=-transactions.cents), "sign")

for date in [pd.NaT, pd.Timestamp("2024-02-02 12:00"), "2024-02-02"]:
    expect_invalid(transactions, "cut-off", date)
    expect_invalid(transactions.assign(posted=date), "posting")

# Change one feature of a named posting at a time.
for field, transaction, value, message in [
    ("kind", "T1", None, "type"),
    ("kind", "T1", "refund", "type"),
    ("linked_to", "T1", "T2", "link"),
    ("linked_to", "T2", None, "link"),
    ("linked_to", "T3", "T1", "Repeated correction link"),
    ("linked_to", "T3", "T3", "Inconsistent"),
    ("service", "T2", "V2", "Inconsistent"),
]:
    invalid = transactions.copy()
    invalid.loc[invalid.id.eq(transaction), field] = value
    expect_invalid(invalid, message)

# A later transfer changes only the snapshots that include its posting date.
future = original.assign(
    id="T4", posted=pd.Timestamp("2024-02-29"), cents=960
)
extended = pd.concat([transactions, future], ignore_index=True)
assert [net_cash(extended, date) for date in dates] == snapshots.net_cents.tolist()
assert net_cash(extended, pd.Timestamp("2024-02-29")) == 6080
print("Invalid histories rejected. Later transfer preserved earlier snapshots.")
