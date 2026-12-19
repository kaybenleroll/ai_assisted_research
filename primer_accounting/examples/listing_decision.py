from bridge import statements
from ledger import close_case, inputs, read

summary, _ = statements(close_case(inputs()))
cash = summary.loc["2026-02", "cash"]
commitments = read("march_commitments", ["date"])
available = cash + commitments.loc[commitments["date"] <= "2026-03-06", "amount"].sum()

# Screen funding at the 6 March purchase and check crew capacity.
# Later receipts and outlays belong to the full dated cash calendar.
offers = read("offers").assign(
    purchase=lambda t: t["units"] * t["unit_cost"],
    contribution=lambda t: t["units"] * (t["price"] - t["unit_cost"] - t["unit_power"])
    - t["freight"],
    cash_after_purchase=lambda t: available - t["purchase"],
    passes_screen=lambda t: (t["cash_after_purchase"] >= 0) & (t["crew_hours"] <= 8),
)
screened = offers.loc[offers["passes_screen"]]
print("6 March purchase funding and capacity screen, J17 unpaid (£, hours)")
print(offers[["offer", "contribution", "cash_after_purchase", "crew_hours",
              "passes_screen"]].to_string(index=False))
print("Check subsequent dated payments and the decline option before choosing.")
assert screened["offer"].tolist() == ["B"]
