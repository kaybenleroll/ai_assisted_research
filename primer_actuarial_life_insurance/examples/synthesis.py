import pandas as pd

# Compare immediate surrender payments with the remaining obligations.
exercise = pd.DataFrame({'fraction': [0.2, 0.6]})
exercise["surrendered"] = 1000 * exercise.fraction
exercise["continuing"] = 1000 - exercise.surrendered
exercise["surrender"] = exercise.surrendered * 500
exercise['continuation'] = exercise.continuing * 650
exercise['total'] = exercise['surrender'] + exercise['continuation']

# Isolate one adverse future-service change in an accounting group.
bridge = pd.DataFrame({'adverse_change': [30_000, 120_000]})
bridge['closing_csm'] = (100_000 - bridge['adverse_change']).clip(lower=0)
bridge['loss'] = (bridge['adverse_change'] - 100_000).clip(lower=0)
bridge["fulfilment"] = 500000 + bridge.adverse_change
bridge["liability"] = bridge.fulfilment + bridge.closing_csm
bridge["liability_change"] = bridge.liability - (500000 + 100000)

# Compare expected claims before and after the mortality revision.
claims = pd.DataFrame({'mortality': [0.01, 0.015]})
claims['gross'] = 1_000 * claims['mortality'] * 100_000
claims['recovery'] = 0.4 * claims['gross']
claims['retained'] = claims['gross'] - claims['recovery']

print(exercise.to_string(index=False))
print(bridge.to_string(index=False))
print(claims.to_string(index=False))

# Compare named rows even if the scenario order changes.
by_fraction = exercise.set_index("fraction")
by_mortality = claims.set_index("mortality")
change = by_fraction.loc[0.6] - by_fraction.loc[0.2]
claim_change = by_mortality.loc[0.015] - by_mortality.loc[0.01]
print("Change in surrender cash and continuing and total obligations (£):")
print(change[["surrender", "continuation", "total"]])
print("Change in expected claims and recovery (£):")
print(claim_change)
print("Undiscounted cash-flow change (£):", -claim_change.retained)
assert change.surrender == 200000 and change.total == -60000
assert claim_change.gross == 500000 and claim_change.retained == 300000

# Hand checks for the three independent scenarios.
assert by_fraction.total.to_dict() == {0.2: 620000, 0.6: 560000}
assert bridge.set_index("adverse_change").loss.to_dict() == {
    30000: 0, 120000: 20000
}
assert by_mortality.retained.to_dict() == {0.01: 600000, 0.015: 900000}
