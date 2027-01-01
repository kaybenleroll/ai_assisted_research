"""Event-year transfer; losses and recoveries in £000."""
# Keep empty years when counting annual exceedances; they are part of the denominator.

import pandas as pd

threshold = 100
retention = 50
limit = 60

def recover(loss):
    return min(max(loss - retention, 0), limit)

# One row per event. Year 1 deliberately has no events.
events = pd.DataFrame({'year': [2, 2, 3, 4, 4],
                       'loss': [80, 70, 120, 100, 100]})
events['ceded'] = (events['loss'] - retention).clip(lower=0, upper=limit)
# Group only after applying the layer to each occurrence.
annual = (events.groupby('year').agg(maximum=('loss', 'max'),
          total=('loss', 'sum'), ceded=('ceded', 'sum'))
          .reindex(range(1, 5), fill_value=0))
annual['net'] = annual['total'] - annual['ceded']
# Compare strict and inclusive thresholds because events exactly at the threshold differ.
counts = [(annual['maximum'] > threshold).sum(),
          (annual['maximum'] >= threshold).sum(),
          (annual['total'] > threshold).sum(),
          (annual['total'] >= threshold).sum()]

proportions = [count / len(annual) for count in counts]
wrong_recovery = recover(annual.loc[4, "total"])
overstatement = annual.loc[4, "ceded"] - wrong_recovery
print("Event recoveries (£000):\n", events)
print("Exceedance proportions and retained overstatement (£000):", proportions, overstatement)
print('Annual event results (£000):\n', annual)
print('Occurrence >, >= and aggregate >, >= counts:', counts)
print('Year 4 per-event ceded and annual-application recovery (£000):',
      annual.loc[4, 'ceded'], recover(annual.loc[4, 'total']))

# Independent hand targets, including the zero year and attachment/exhaustion.

assert annual.loc[1, 'total'] == 0
assert events.loc[events['year'] == 4, 'loss'].tolist() == [100, 100]
assert annual['maximum'].tolist() == [0, 80, 120, 100]
assert annual['total'].tolist() == [0, 150, 120, 200]
assert counts == [1, 2, 3, 3] and len(annual) == 4
assert [recover(x) for x in (0, 50, 80, 100, 110, 120)] == [0, 0, 30, 50, 60, 60]
assert annual['ceded'].tolist() == [0, 50, 60, 100]
assert annual['net'].tolist() == [0, 100, 60, 100]
assert recover(annual.loc[4, 'total']) == 60
assert overstatement == 40
