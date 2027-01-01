"""Check the primer's deterministic, fully penalised logistic regression."""

from math import exp, hypot, isfinite, log, log1p, sqrt
from typing import NamedTuple


TRAIN_SIZE = 48
LAMBDA = 0.1
ITERATIONS = 60
CHECKPOINTS = {0, 1, 2, 5, 10, 20, 50, 60}


def raw_observation(i):
    # Integer recurrences make the fixture identical across languages.
    x1 = (((37 * i + 11) % 101) - 50) / 15.0
    x2 = (((53 * i + 7) % 97) - 48) / 15.0
    noise = (((29 * i + 3) % 19) - 9) / 4.0
    y = int(0.3 + 1.2 * x1 - 0.9 * x2 + noise >= 0.0)
    return x1, x2, y


raw = [raw_observation(i) for i in range(72)]
raw_train, raw_validation = raw[:TRAIN_SIZE], raw[TRAIN_SIZE:]
means = tuple(sum(row[j] for row in raw_train) / len(raw_train)
              for j in (0, 1))
scales = tuple(sqrt(sum((row[j] - means[j]) ** 2 for row in raw_train)
                    / len(raw_train)) for j in (0, 1))


def prepare(rows):
    x = [(1.0, (row[0] - means[0]) / scales[0],
          (row[1] - means[1]) / scales[1]) for row in rows]
    y = [row[2] for row in rows]
    return x, y


X_TRAIN, Y_TRAIN = prepare(raw_train)
X_VALIDATION, Y_VALIDATION = prepare(raw_validation)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def softplus(score):
    return max(score, 0.0) + log1p(exp(-abs(score)))


def sigmoid(score):
    if score >= 0.0:
        return 1.0 / (1.0 + exp(-score))
    value = exp(score)
    return value / (1.0 + value)


def data_loss(theta, x, y):
    return sum(softplus((1 - 2 * target) * dot(row, theta))
               for row, target in zip(x, y)) / len(y)


class Fit(NamedTuple):
    objective: float
    loss: float
    penalty: float
    gradient: tuple[float, ...]


def objective_gradient(theta, x=X_TRAIN, y=Y_TRAIN):
    residuals = [(1 - 2 * target) * sigmoid((1 - 2 * target) * dot(row, theta))
                 for row, target in zip(x, y)]
    gradient = [sum(residual * row[j]
                    for row, residual in zip(x, residuals)) / len(y)
                + LAMBDA * theta[j] for j in range(3)]
    penalty = 0.5 * LAMBDA * dot(theta, theta)
    loss = data_loss(theta, x, y)
    return Fit(loss + penalty, loss, penalty, tuple(gradient))


def metrics(theta, x, y):
    probabilities = [sigmoid(dot(row, theta)) for row in x]
    loss = data_loss(theta, x, y)
    accuracy = sum((p >= 0.5) == bool(target)
                   for p, target in zip(probabilities, y)) / len(y)
    brier = sum((p - target) ** 2
                for p, target in zip(probabilities, y)) / len(y)
    return loss, accuracy, brier


# Since sigma(s)(1-sigma(s)) <= 1/4, this trace bound is a valid global
# Lipschitz bound for the penalised gradient. It is conservative but explicit.
smoothness_bound = (sum(dot(row, row) for row in X_TRAIN)
                    / (4.0 * len(X_TRAIN)) + LAMBDA)
step_size = 1.0 / smoothness_bound


class Diagnostic(NamedTuple):
    step: int
    theta: tuple[float, ...]
    fit: Fit
    gradient_norm: float


theta = (0.0, 0.0, 0.0)
trace = []
for k in range(ITERATIONS + 1):
    fit = objective_gradient(theta)
    trace.append(Diagnostic(k, theta, fit, hypot(*fit.gradient)))
    if k < ITERATIONS:
        theta = tuple(coef - step_size * grad
                      for coef, grad in zip(theta, fit.gradient))

# The checks distinguish implementation correctness from held-out behaviour.
values = [row.fit.objective for row in trace]
assert all(right <= left + 1e-14
           for left, right in zip(values, values[1:]))
assert trace[-1].gradient_norm < 1e-8
assert all(isfinite(row.gradient_norm) and isfinite(row.fit.objective)
           and isfinite(row.fit.loss) and isfinite(row.fit.penalty)
           for row in trace)

# Check the training objective's directional derivative at a fixed probe.
probe = (0.2, -0.3, 0.4)
direction = (0.5, -0.4, sqrt(0.59))
h = 1e-6
plus = tuple(value + h * delta for value, delta in zip(probe, direction))
minus = tuple(value - h * delta for value, delta in zip(probe, direction))
finite_difference = ((objective_gradient(plus).objective
                      - objective_gradient(minus).objective) / (2.0 * h))
analytic = dot(objective_gradient(probe).gradient, direction)
relative_error = abs(finite_difference - analytic) / max(1.0, abs(analytic))
assert relative_error < 1e-8

# Reverse both training arrays together.
reversed_result = objective_gradient(probe, tuple(reversed(X_TRAIN)),
                                     tuple(reversed(Y_TRAIN)))
original_result = objective_gradient(probe)
assert abs(reversed_result.objective - original_result.objective) < 1e-15
assert max(abs(a - b)
           for a, b in zip(reversed_result.gradient,
                           original_result.gradient)) < 1e-15

# Check the scalar loss separately at extreme margins.
assert abs(softplus(-40.0) / 4.248354255291589e-18 - 1.0) < 1e-14
assert isfinite(softplus(1000.0)) and softplus(1000.0) == 1000.0

print(f"regularised logistic: train={len(Y_TRAIN)} "
      f"validation={len(Y_VALIDATION)} lambda={LAMBDA:.3f}")
print(f"global smoothness bound={smoothness_bound:.6f} step={step_size:.6f}")
print("step     objective      data_loss        penalty     "
      "|gradient|       |theta|")
for row in trace:
    if row.step in CHECKPOINTS:
        fit = row.fit
        print(f"{row.step:4d}  {fit.objective:13.8f}  {fit.loss:13.8f}"
              f"  {fit.penalty:13.8f}  {row.gradient_norm:13.6e}"
              f"  {hypot(*row.theta):13.6e}")

# Report unpenalised metrics only after the fit is complete.
train_loss, train_accuracy, train_brier = metrics(theta, X_TRAIN, Y_TRAIN)
validation_loss, validation_accuracy, validation_brier = metrics(
    theta, X_VALIDATION, Y_VALIDATION)
print("final theta=(" + ", ".join(f"{value:.6f}" for value in theta) + ")")
print(f"train:      log_loss={train_loss:.6f} "
      f"accuracy={train_accuracy:.3f} brier={train_brier:.6f}")
print(f"validation: log_loss={validation_loss:.6f} "
      f"accuracy={validation_accuracy:.3f} brier={validation_brier:.6f}")
print(f"directional derivative relative error: {relative_error:.3e}")

# Check the displayed held-out metrics independently at this fitted theta.
# Scores are moderate here, so the probability form is safe for this fixture.
probabilities = [1 / (1 + exp(-dot(row, theta))) for row in X_VALIDATION]
log_loss = -sum(log(p if target else 1 - p)
                for p, target in zip(probabilities, Y_VALIDATION)) / len(Y_VALIDATION)
correct = sum(int(p >= 0.5) == target
              for p, target in zip(probabilities, Y_VALIDATION))
accuracy = correct / len(Y_VALIDATION)
brier = sum((p - y) ** 2 for p, y in zip(probabilities, Y_VALIDATION)) / len(Y_VALIDATION)
assert abs(validation_loss - log_loss) < 1e-14
assert validation_accuracy == accuracy
assert abs(validation_brier - brier) < 1e-14

# Reference values apply only to the published split and penalty.
if TRAIN_SIZE == 48 and LAMBDA == 0.1:
    assert abs(validation_loss - 0.404145) < 5e-7
    assert validation_accuracy == 20 / 24
    assert abs(validation_brier - 0.124090) < 5e-7
assert trace[-1].fit.objective < trace[0].fit.objective - 0.1

# Additional scalar loss and gradient checks.
for score, target, expected in [(40.0, 1, 4.248354255291589e-18),
                                (-40.0, 0, 4.248354255291589e-18),
                                (0.0, 1, log1p(1.0)),
                                (1000.0, 0, 1000.0),
                                (-1000.0, 1, 1000.0)]:
    actual = softplus((1 - 2 * target) * score)
    assert isfinite(actual) and abs(actual / expected - 1.0) < 1e-14

assert abs(sigmoid(-40.0) / 4.248354255291589e-18 - 1.0) < 1e-14
extreme = objective_gradient((40.0, 0.0, 0.0), [(1.0, 1.0, 0.0)], [1])
# The first feature coefficient is zero, so its penalty gradient is zero.
_, feature_gradient, _ = extreme.gradient
assert abs(feature_gradient / -4.248354255291589e-18 - 1.0) < 1e-14


# Independent scalar example. Adam does not update the fitted coefficients.
# First Adam update with zero moments: bias correction recovers g and g².
g = -2.0
beta1, beta2 = 0.9, 0.999
delta, alpha = 1e-8, 0.1
m, v = (1 - beta1) * g, (1 - beta2) * g * g
mhat, vhat = m / (1 - beta1), v / (1 - beta2)
assert abs(mhat - g) < 1e-14 and abs(vhat - g * g) < 1e-14
assert abs((-alpha * mhat / (sqrt(vhat) + delta)) - 0.0999999995) < 1e-14
