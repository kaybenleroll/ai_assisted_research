import pandas as pd

premium = 100000 * 0.01 / 1.03 + 30
for interest in (0.01, 0.03):
    reserve = 0.0
    rows = []
    for year in range(9, 3, -1):
        next_reserve = reserve
        reserve = (1000 + 0.99 * next_reserve) / (1 + interest) - premium + 20
        rows.append({'time': year, 'reserve': reserve, 'next_reserve': next_reserve})
    table = pd.DataFrame(rows).sort_values('time')
    # Independent geometric-sum and roll-forward benchmarks.
    if interest == 0.01:
        targets = (52.68245718, 44.33515760, 1043.891806)
    else:
        targets = (-54.46773820, -46.26441449, 954.198230)
    actual = (table.iloc[0]['reserve'], table.iloc[0]['next_reserve'],
              (table.iloc[0]['reserve'] + premium - 20) * (1 + interest))
    assert all(abs(a - b) < 0.00001 for a, b in zip(actual, targets))
    print(f'interest {interest:.0%}')
    print(table.round(4).to_string(index=False))
    row = table.iloc[0]
    left = (row['reserve'] + premium - 20) * (1 + interest)
    right = 1000 + 0.99 * row['next_reserve']
    print('year-four roll-forward:', round(left, 4), '=', round(right, 4))
