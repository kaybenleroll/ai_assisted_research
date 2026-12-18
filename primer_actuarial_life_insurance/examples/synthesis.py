import pandas as pd

# Compare immediate surrender payments with the remaining obligations.
exercise = pd.DataFrame({'fraction': [0.2, 0.6]})
exercise['surrender'] = 1_000 * exercise['fraction'] * 500
exercise['continuation'] = 1_000 * (1 - exercise['fraction']) * 650
exercise['total'] = exercise['surrender'] + exercise['continuation']

# Isolate one adverse future-service change in an accounting group.
bridge = pd.DataFrame({'adverse_change': [30_000, 120_000]})
bridge['closing_csm'] = (100_000 - bridge['adverse_change']).clip(lower=0)
bridge['loss'] = (bridge['adverse_change'] - 100_000).clip(lower=0)
bridge['liability'] = 500_000 + bridge['adverse_change'] + bridge['closing_csm']

# Compare expected claims before and after the mortality revision.
claims = pd.DataFrame({'mortality': [0.01, 0.015]})
claims['gross'] = 1_000 * claims['mortality'] * 100_000
claims['recovery'] = 0.4 * claims['gross']
claims['retained'] = claims['gross'] - claims['recovery']

print(exercise.to_string(index=False))
print(bridge.to_string(index=False))
print(claims.to_string(index=False))

# Hand checks for the three independent scenarios.
assert list(exercise["total"]) == [620000, 560000]
assert list(bridge["loss"]) == [0, 20000]
assert list(claims["retained"]) == [600000, 900000]
