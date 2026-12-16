"""Event-year transfer; losses and recoveries in £000."""
years = [[], [80, 70], [120], [100, 100]]
threshold, retention, limit = 100, 50, 60
maxima = [max(year, default=0) for year in years]
totals = [sum(year) for year in years]
recover = lambda loss: min(max(loss - retention, 0), limit)
ceded = [sum(recover(loss) for loss in year) for year in years]
net = [gross - recovery for gross, recovery in zip(totals, ceded)]
counts = [sum(x > threshold for x in maxima),
          sum(x >= threshold for x in maxima),
          sum(x > threshold for x in totals),
          sum(x >= threshold for x in totals)]
# Independent hand targets, including the zero year and attachment/exhaustion.
assert maxima == [0, 80, 120, 100] and totals == [0, 150, 120, 200]
assert counts == [1, 2, 3, 3] and len(years) == 4
assert [recover(x) for x in (0, 50, 80, 100, 110, 120)] == [0, 0, 30, 50, 60, 60]
assert ceded == [0, 50, 60, 100] and net == [0, 100, 60, 100]
assert recover(totals[3]) == 60 and ceded[3] - recover(totals[3]) == 40
print('maxima, totals, ceded, net (£000):', maxima, totals, ceded, net)
print('occurrence >, >=; aggregate >, >= counts out of four:', counts)
