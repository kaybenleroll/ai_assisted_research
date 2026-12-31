import pandas as pd


entrants = 1000

def value_annuity(q, certain_years):
    if not 0 <= q <= 1 or certain_years not in range(11):
        raise ValueError("q and certain years outside supported range")

    year = pd.Series(range(1, 11))
    survival = (1 - q) ** year
    discount = (1 / 1.03) ** year
    payment_probability = survival.where(year > certain_years, 1.0)

    # The certain-period payment continues to a beneficiary after death.
    table = pd.DataFrame(
        {
            "year": year,
            "survival": survival,
            "payment_probability": payment_probability,
            "discount": discount,
            "recipients": entrants * payment_probability,
            "expected_income": 10000 * payment_probability,
        }
    )

    table["cohort_income"] = entrants * table.expected_income
    table["payment_pv"] = table.expected_income * discount
    return table, table["payment_pv"].sum()


values = {}
for label, q, certain in [
    ("life only", 0.01, 0),
    ("five years certain", 0.01, 5),
    ("lower mortality", 0.005, 0),
    ("lower mortality, five years certain", 0.005, 5),
    ("three years certain", 0.01, 3),
]:
    schedule, value = value_annuity(q, certain)
    values[q, certain] = value
    print(label)
    print(schedule.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(f"expected present value={value:.2f}")

# Separate life-only income from the death benefit at the same mortality.
for q in (0.01, 0.005):
    term = sum(100000 * (1 - q)**(year - 1) * q / 1.03**year
               for year in range(1, 11))
    uplift = values[q, 5] - values[q, 0]
    print("Mortality, term EPV, life-only EPV and five-year uplift (£):",
          q, term, values[q, 0], uplift)
print("Life-only increase (£):", values[0.005, 0] - values[0.01, 0])
print("Base life-only cohort EPV (£):", entrants * values[0.01, 0])

# A different policy offers immediate surrender. No continuation value is assumed.
opening, fraction, payment = 1000, 0.35, 500
surrendered = opening * fraction
print("Surrendered, continuing and immediate outgo (£):",
      surrendered, opening - surrendered, surrendered * payment)
assert surrendered == 350 and surrendered * payment == 175000
assert abs(term - 4175.50) < 0.005
assert abs(values[0.01, 3] - 81502.53) < 0.005

# Geometric-series benchmark for the five-year certain contract.
assert abs(value_annuity(0.01, 5)[1] - 82275.39697905781) < 1e-8
