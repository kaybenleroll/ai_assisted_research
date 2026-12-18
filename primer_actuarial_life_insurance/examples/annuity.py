import pandas as pd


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
            "payment_pv": 10000 * payment_probability * discount,
        }
    )

    return table, table["payment_pv"].sum()


for label, q, certain in [
    ("life only", 0.01, 0),
    ("five years certain", 0.01, 5),
    ("lower mortality", 0.005, 0),
    ("three years certain", 0.01, 3),
]:
    schedule, value = value_annuity(q, certain)
    print(label)
    print(schedule.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(f"expected present value={value:.2f}")

# Geometric-series benchmark for the five-year certain contract.
assert abs(value_annuity(0.01, 5)[1] - 82275.39697905781) < 1e-8
