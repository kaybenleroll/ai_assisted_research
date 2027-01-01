import numpy as np
from scipy.optimize import minimize
x=np.linspace(-1.5,1.5,24)
g=np.tile([0.,1.],12)
y=np.array([1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7])
effort=np.tile([1.,2.,1.5],8)
X=np.column_stack([np.ones(24),x,g])
theta=2.

training_offset = np.log(effort)
prediction_design = np.array([[1, -.7, 0], [1, .8, 1]])
prediction_offset = np.log([1.3, 2.1])


def objective(beta):
    eta = X @ beta + training_offset
    return np.sum((y + theta) * np.logaddexp(np.log(theta), eta) - y * eta)


fit = minimize(objective, np.zeros(3), method="BFGS", tol=1e-9)
mu = np.exp(X @ fit.x + training_offset)
prediction = np.exp(prediction_design @ fit.x + prediction_offset)
print("coefficients", fit.x, "prediction", prediction)

# Precision loss can be reported near a stationary point. Check the score directly.
score = X.T @ ((y - mu) / (1 + mu / theta))
print("optimiser", fit.message, "maximum absolute score", max(abs(score)))
assert np.max(np.abs(score)) < 1e-5
assert np.max(np.abs(prediction - [1.6070231217, 6.0269527481])) < 1e-5
