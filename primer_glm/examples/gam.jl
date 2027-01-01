# Fixed-penalty truncated-power cubic spline
# Reference fit is gam.R (mgcv).
using LinearAlgebra, ForwardDiff, Printf
x=collect(range(-1.5,1.5,length=24))
y=[1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7]

knot = 0.0
design(x) = hcat(ones(length(x)), x, x .^ 2, x .^ 3, max.(x .- knot, 0) .^ 3)
X = design(x)
# The intercept and linear term are unpenalised.
S = Diagonal([0., 0., 4., 4., 4.])

function objective(beta)
    eta = X * beta
    sum(exp.(eta) - y .* eta) + dot(beta, S * beta) / 2
end

beta = zeros(size(X, 2))
for _ in 1:30
    gradient = ForwardDiff.gradient(objective, beta)
    hessian = ForwardDiff.hessian(objective, beta)
    # Newton step for the penalised objective.
    global beta = beta - hessian \ gradient
    maximum(abs.(gradient)) < 1e-9 && break
end

test_x = [-.7, .8]
prediction_design = design(test_x)
prediction = exp.(prediction_design * beta)
score = maximum(abs.(ForwardDiff.gradient(objective, beta)))
println("penalised coefficients ", beta, " prediction ", prediction, " max score ", score)

reference = [.9567229578, .4313560726, -.0098296418, .0106001189, .0523179112]
@assert score < 1e-7 && maximum(abs.(beta - reference)) < 1e-5
@assert maximum(abs.(prediction - [1.90850715, 3.77247346])) < 1e-5
