from bridge import statements
from ledger import close_case, inputs, read

records = inputs()
closes = close_case(records)
summary, bridge = statements(closes)

cash = summary.loc["2026-02", "cash"]
commitments = read("march_commitments", ["date"])
due = commitments.loc[commitments["date"] <= "2026-03-06"]
available = cash + due["amount"].sum()

# Contribution measures the gain. Cash and crew determine feasibility.
# Later receipts and outlays belong to the full dated cash calendar.
offers = read("offers")
offers = offers.assign(
    purchase=lambda offer: offer["units"] * offer["unit_cost"],
    contribution=lambda offer: (
        offer["units"] * (offer["price"] - offer["unit_cost"] - offer["unit_power"])
        - offer["freight"]
    ),
    cash_after_purchase=lambda offer: available - offer["purchase"],
    passes_screen=lambda offer: (
        (offer["cash_after_purchase"] >= 0) & (offer["crew_hours"] <= 8)
    ),
)
screened = offers.loc[offers["passes_screen"]]

print("6 March purchase funding and capacity screen, J17 unpaid (£, hours)")
print(offers[["offer", "contribution", "cash_after_purchase", "crew_hours",
              "passes_screen"]].to_string(index=False))
print("Check subsequent dated payments and the decline option before choosing.")

# Check the original fixture after reporting the result.
assert screened["offer"].tolist() == ["B"]
