"""Exercise the primer's Elo update and score-token expectation offline."""

import math


def elo_update(rating_a: float, rating_b: float,
               outcome: float, k_factor: float = 32) -> tuple[float, float]:
    """
    outcome: 1.0 if A won, 0.5 if draw, 0.0 if B won.
    Returns updated (rating_a, rating_b).
    """
    expected_a = 1 / (1 + 10 ** ((rating_b - rating_a) / 400))
    expected_b = 1 - expected_a
    new_rating_a = rating_a + k_factor * (outcome - expected_a)
    new_rating_b = rating_b + k_factor * ((1 - outcome) - expected_b)
    return new_rating_a, new_rating_b


def score_probabilities(logprobs: dict[str, float]) -> dict[str, float]:
    """Normalise the five alternatives at one score position."""
    if set(logprobs) != {"1", "2", "3", "4", "5"}:
        raise ValueError("supply all five score tokens")

    try:
        weights = {token: math.exp(lp) for token, lp in logprobs.items()}
    except OverflowError as error:
        raise ValueError("score weights must have a finite total") from error
    total = sum(weights.values())
    if not math.isfinite(total) or total <= 0:
        raise ValueError("score weights need a finite positive total")

    return {token: weight / total for token, weight in weights.items()}


def expected_score(probabilities: dict[str, float]) -> float:
    return sum(int(token) * p for token, p in probabilities.items())


def g_eval_score(logprobs: dict[str, float]) -> float:
    probabilities = score_probabilities(logprobs)
    return expected_score(probabilities)


# Common K, complementary scores, and finite ratings; equal-rating draws do
# not move either rating. Unequal-rating draws generally do change ratings.
tol = 1e-10  # absolute tolerance for floating-point rating arithmetic
close = lambda a, b: math.isclose(a, b, rel_tol=0, abs_tol=tol)
assert elo_update(1500, 1500, 0.5) == (1500, 1500)
for rating_a, rating_b in [(1500, 1500), (1600, 1400)]:
    for outcome in (0.0, 0.5, 1.0):
        new_a, new_b = elo_update(rating_a, rating_b, outcome)
        assert close(new_a - rating_a, -(new_b - rating_b))
        assert close(new_a + new_b, rating_a + rating_b)
assert elo_update(1500, 1500, 1.0) == (1516, 1484)
assert elo_update(1600, 1400, 0.5)[0] < 1600

# Fixed positive token weights stand in for probabilities from one position;
# no model is called. Normalisation gives (1+4+9+16+25)/15 = 11/3.
weights = {str(i): float(i) for i in range(1, 6)}
logprobs = {token: math.log(weight) for token, weight in weights.items()}
probabilities = score_probabilities(logprobs)
score = expected_score(probabilities)
uniform_logprobs = {token: 0.0 for token in weights}
uniform = score_probabilities(uniform_logprobs)
uniform_score = expected_score(uniform)

print(f"Elo invariants hold; fixed score-token expectation: {score:.12f}")
print(f"Uniform score: {uniform_score:.1f}, probability mass: {sum(uniform.values()):.1f}")

# Check both the distribution and the expectation.
assert close(sum(probabilities.values()), 1.0)
assert close(sum(uniform.values()), 1.0)
assert all(close(p, 0.2) for p in uniform.values())
assert 1 <= score <= 5
assert close(score, 11 / 3)
assert close(uniform_score, 3.0)

# Each criterion has its own complete set of score-position weights. These are
# fabricated inputs, not output from a judge or evidence of calibration.
criterion_weights = {
    "accuracy": (1, 1, 1, 1, 6),
    "accessibility": (6, 1, 1, 1, 1),
}
criterion_scores = {
    name: g_eval_score({str(i): math.log(weight) for i, weight in enumerate(values, 1)})
    for name, values in criterion_weights.items()
}
assert close(criterion_scores["accuracy"], 4.0)
assert close(criterion_scores["accessibility"], 2.0)
print(f"Illustrative separate criterion scores: {criterion_scores}")
