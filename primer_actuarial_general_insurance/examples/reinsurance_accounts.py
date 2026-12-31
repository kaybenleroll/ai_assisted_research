"""Synthetic reinsurance and insurance-result comparisons; amounts in £000."""
import pandas as pd

# Three claims belong to the same annual aggregate, each a separate occurrence.
# The occurrence layer has sufficient reinstatement, at zero added premium.
events = pd.DataFrame({"event": ["A", "B", "C"], "gross": [100.0, 200.0, 300.0]})
quota = 0.25
events["quota_share"] = events.gross * quota
events["occurrence_layer"] = (events.gross - 100).clip(lower=0, upper=50)
annual_gross = events.gross.sum()
quota_total = events.quota_share.sum()
occurrence_total = events.occurrence_layer.sum()
print("Annual gross, quota and occurrence totals (£000):", annual_gross, quota_total, occurrence_total)
stop_loss = min(max(annual_gross - 300, 0), 200)
print("Event recoveries:\n", events.to_string(index=False))
print("Annual aggregate stop-loss recovery:", stop_loss)

# Illustrative annual prices: quota premium less commission, and an
# occurrence layer using this single year as a stipulated expected recovery.
quota_premium = 1000 * quota
commission = quota_premium * .20
quota_net_premium = quota_premium - commission
print("Gross ceded premium and commission (£000):", quota_premium, commission)
layer_premium = occurrence_total / (1 - 0.20)
print("Reinsurer quota premium net of ceding commission:", quota_net_premium)
print("Occurrence-layer indication:", layer_premium)
assert events.quota_share.sum() == 150
assert events.occurrence_layer.sum() == 100
assert stop_loss == 200
assert quota_net_premium == 200 and layer_premium == 125

# A separate comparable historical quarter supplies 400 / 350.
# The cedant reports a delayed quarter: historical final/reported ratio is
# stipulated rather than estimated from a reliable sample.
inward = pd.DataFrame({"quarter": ["Q1", "Q2"], "reported": [100.0, 200.0],
                       "selected_factor": [1.0, 400 / 350], "paid": [100.0, 80.0]})
inward["ultimate"] = inward.reported * inward.selected_factor
inward["unpaid"] = inward.ultimate - inward.paid
print("Inward reinsurance estimate:\n", inward.to_string(index=False))
delayed_quarter = inward.set_index("quarter").loc["Q2"]
assert abs(delayed_quarter["ultimate"] - 1600 / 7) < 1e-10
assert abs(delayed_quarter["unpaid"] - 1040 / 7) < 1e-10

# Compare a loss-and-expense underwriting result with cash on the same book.
# Assume all premiums and expenses are paid in cash and no other cash flows.
accounts = pd.DataFrame({"earned_premium": [1000.0], "incurred_loss": [650.0],
                         "expenses": [250.0], "claims_paid": [400.0]})
accounts["underwriting_result"] = (
    accounts.earned_premium - accounts.incurred_loss - accounts.expenses
)
accounts["cash_change"] = accounts.earned_premium - accounts.claims_paid - accounts.expenses
accounts["cash_less_underwriting"] = accounts.cash_change - accounts.underwriting_result
accounts["incurred_unpaid"] = accounts.incurred_loss - accounts.claims_paid
assert accounts.cash_less_underwriting.equals(accounts.incurred_unpaid)
print("Simplified financial comparison:\n", accounts.to_string(index=False))
assert accounts.loc[0, "underwriting_result"] == 100
assert accounts.loc[0, "cash_change"] == 350
