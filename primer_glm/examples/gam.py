"""Poisson fit with fixed-penalty truncated-power cubic spline
compare gam.R and mgcv."""
import numpy as np
from scipy.optimize import root
x=np.linspace(-1.5,1.5,24)
y=np.array([1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7])

knot = 0


def design(x):
    return np.column_stack([np.ones(len(x)), x, x**2, x**3, np.maximum(x - knot, 0)**3])


X = design(x)
# The intercept and linear term are unpenalised.
S = np.diag([0, 0, 4, 4, 4])


def objective(beta):
    eta = X @ beta
    return np.sum(np.exp(eta) - y * eta) + beta @ S @ beta / 2


def gradient(beta):
    return X.T @ (np.exp(X @ beta) - y) + S @ beta


def hessian(beta):
    return X.T @ (np.exp(X @ beta)[:, None] * X) + S


# Solve the score equations with the objective Hessian as their Jacobian.
fit = root(gradient, np.zeros(X.shape[1]), jac=hessian, tol=1e-10)
test_x = np.array([-.7, .8])
prediction_design = design(test_x)
prediction = np.exp(prediction_design @ fit.x)
score = max(abs(gradient(fit.x)))
print("penalised coefficients", fit.x, "prediction", prediction, "max score", score)

assert fit.success, fit.message
assert score < 1e-7
assert np.allclose(fit.x, [.9567229578, .4313560726, -.0098296418,
                           .0106001189, .0523179112], atol=1e-5)
assert np.allclose(prediction, [1.90850715, 3.77247346], atol=1e-5)
