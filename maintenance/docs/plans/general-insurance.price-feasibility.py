def price(ultimate, exposure, trend, expense, margin):
    if exposure <= 0 or 1 - (expense + margin) <= 1e-12:
        raise ValueError('denominators must be positive')
    return ultimate / exposure * (1 + trend) / (1 - expense - margin)
assert abs(price(600000, 1000, .05, .25, .05) - 900) < 1e-10
for exposure, expense, margin in [(0,.25,.05),(1000,.7,.3),(1000,.8,.3),(1000,.7,.3-5e-13)]:
    try: price(600000,exposure,.05,expense,margin)
    except ValueError: pass
    else: raise AssertionError('invalid denominator accepted')
print('Python price 900; nonpositive denominators rejected')
