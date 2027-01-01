import pandas as pd

events = pd.read_csv("examples/events.csv", parse_dates=["posting_date", "due_date"])
close = pd.Timestamp("2026-02-28")
posted = events.loc[events["posting_date"] <= close]

# Start with delivered credit invoices; allocate receipts by invoice ID.
invoices = posted.loc[posted["event_type"] == "credit_sale",
                      ["source_id", "party", "due_date", "amount"]]
receipts = posted.loc[posted["event_type"] == "receipt"]
paid = receipts.groupby("settles")["amount"].sum().rename("paid")

invoices = invoices.rename(columns={"source_id": "invoice", "amount": "billed"})
open_items = invoices.merge(
    paid, left_on="invoice", right_index=True, how="left", validate="one_to_one",
)
open_items["paid"] = open_items["paid"].fillna(0).astype(int)
open_items["outstanding"] = open_items["billed"] - open_items["paid"]
open_items["days_overdue"] = (close - open_items["due_date"]).dt.days.clip(lower=0)

print("Customer ledger at 28 February 2026 (£)")
print(open_items.to_string(index=False))

# Check the original fixture after reporting the result.
assert open_items["outstanding"].sum() == 42000
