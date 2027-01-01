import numpy as np
x=np.linspace(-1.5,1.5,24)
g=np.tile([0.,1.],12)
ybin=np.array([0,1,0,0,1,0,1,0,0,1,1,0,1,1,0,1,1,0,1,1,1,0,1,1])
ycount=np.array([1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7])
effort=np.tile([1.,2.,1.5],8)
ygauss=4+.7*x+.4*g+np.tile([-.3,.2,.1,-.2],6)
ygamma=np.exp(.5+.3*x+.2*g)*np.tile([.7,1.2,.9,1.3],6)
X = np.column_stack([np.ones(len(x)), x, g])
P = np.array([[1, -.7, 0], [1, .8, 1]])
prediction_effort = np.array([1.3, 2.1])


def fit(y, family, training_offset):
    beta = np.zeros(X.shape[1])
    for _ in range(200):
        eta = X @ beta + training_offset
        # Derivative of the inverse link and variance at unit dispersion.
        if family == "gaussian":
            mu = eta
            derivative = variance = np.ones_like(x)
        elif family == "binomial":
            mu = 1 / (1 + np.exp(-eta))
            derivative = variance = mu * (1 - mu)
        elif family == "poisson":
            mu = np.exp(eta)
            derivative = variance = mu
        else:  # Gamma with log link
            mu = np.exp(eta)
            derivative = mu
            variance = mu ** 2

        # Remove the fixed offset before solving for the free coefficients.
        weight = derivative ** 2 / variance
        adjusted = eta + (y - mu) / derivative - training_offset
        updated = np.linalg.solve(X.T @ (weight[:, None] * X),
                                  X.T @ (weight * adjusted))
        if np.max(abs(updated - beta)) < 1e-12:
            return updated
        beta = updated
    raise RuntimeError(f"{family} did not converge")


responses = {"gaussian": ygauss, "binomial": ybin, "poisson": ycount, "gamma": ygamma}
predictions = {}
for family, y in responses.items():
    training_offset = np.log(effort) if family == "poisson" else np.zeros(len(x))
    beta = fit(y, family, training_offset)

    # The new visits have their own effort, distinct from training effort.
    prediction_offset = np.log(prediction_effort) if family == "poisson" else 0
    eta = P @ beta + prediction_offset
    if family == "gaussian":
        prediction = eta
    elif family == "binomial":
        prediction = 1 / (1 + np.exp(-eta))
    else:
        prediction = np.exp(eta)
    predictions[family] = prediction
    print(family, "response means", *[f"{v:.10f}" for v in prediction])

# Fixed-design benchmarks for the two original rows.
reference={'gaussian':[3.41,4.96], 'binomial':[.5602052091,.6537850817], 'poisson':[1.5197656922,5.8214687823], 'gamma':[1.0600187949,3.2313426836]}
for family, expected in reference.items():
    assert np.max(np.abs(predictions[family] - expected)) < 1e-7
