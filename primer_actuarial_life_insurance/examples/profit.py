import pandas as pd

# Premium is fixed at issue; compare two subsequent mortality assumptions.
premium = 100000 * 0.01 / 1.03 + 30
for mortality in (0.01, 0.015):
    # Start-of-year net premiums earn interest before year-end claims.
    years = pd.DataFrame({'year': range(1, 11)})
    years['in_force'] = 1000 * (1 - mortality) ** (years['year'] - 1)
    years['start_net'] = years['in_force'] * (premium - 20)
    years['claims'] = years['in_force'] * mortality * 100000
    years['year_end_surplus'] = years['start_net'] * 1.03 - years['claims']

    # Independent benchmarks from the allowance and geometric cash-flow sums.
    expected_first, expected_pv = ((10300, 84216.6113) if mortality == 0.01
                                   else (-489700, -3920644.9488))
    present_value = (years['year_end_surplus'] / 1.03 ** years['year']).sum()
    assert abs(years['year_end_surplus'].iloc[0] - expected_first) < 0.01
    assert abs(present_value - expected_pv) < 0.01

    print(f'\nmortality = {mortality:.1%}')
    print(years.round(2).to_string(index=False))
    print('issue-date PV:', round(present_value, 2))
