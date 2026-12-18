import pandas as pd


def price(q, lapse):
    # Both inputs describe mutually exclusive exits in the same year.
    if not (0 <= q <= 1 and 0 <= lapse <= 1 and q + lapse <= 1):
        raise ValueError("q and lapse must be non-negative and sum to at most one")

    year = pd.Series(range(1, 11))
    in_force_probability = (1 - q - lapse) ** (year - 1)
    death_probability = in_force_probability * q
    lapse_probability = in_force_probability * lapse
    discount_factor = 1 / 1.03

    # Counts describe the cohort; present values are per issued policy.
    table = pd.DataFrame(
        {
            "year": year,
            "in_force": 1000 * in_force_probability,
            "deaths": 1000 * death_probability,
            "lapses": 1000 * lapse_probability,
            "benefit_pv": 100000 * death_probability * discount_factor**year,
            "premium_unit_pv": in_force_probability * discount_factor ** (year - 1),
        }
    )

    # Equate the expected present values of benefits and premiums.
    benefit = table["benefit_pv"].sum()
    annuity = table["premium_unit_pv"].sum()
    net_premium = benefit / annuity

    return table, benefit, annuity, net_premium


for label, lapse in [("base", 0), ("lapse", 0.02)]:
    table, benefit, annuity, net = price(q=0.01, lapse=lapse)
    gross = net + 20 + 10

    print(label)
    print(table.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(
        f"benefit={benefit:.6f} annuity={annuity:.6f} "
        f"net={net:.6f} gross={gross:.6f}"
    )

# Independent benchmark for the stated base assumptions.
assert abs(price(0.01, 0)[3] - 970.873786407767) < 1e-8
