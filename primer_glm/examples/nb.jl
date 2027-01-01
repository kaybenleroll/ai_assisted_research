using LinearAlgebra, ForwardDiff, Printf
x=collect(range(-1.5,1.5,length=24))
 g=repeat([0.,1.],12)
 y=[1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7]
 effort=repeat([1.,2.,1.5],8)
 X=hcat(ones(24),x,g)
 theta=2.

training_offset = log.(effort)
prediction_design = [1. -.7 0.; 1. .8 1.]
prediction_offset = log.([1.3, 2.1])

function objective(beta)
    eta = X * beta + training_offset
    sum((y .+ theta) .* log.(theta .+ exp.(eta)) - y .* eta)
end

beta = zeros(size(X, 2))
for _ in 1:30
    gradient = ForwardDiff.gradient(objective, beta)
    hessian = ForwardDiff.hessian(objective, beta)
    # Solve the local quadratic for a Newton step without forming an inverse.
    step = hessian \ gradient
    global beta = beta - step
    maximum(abs.(gradient)) < 1e-9 && break
end

prediction = exp.(prediction_design * beta + prediction_offset)
@printf("coefficients %.10f %.10f %.10f\n", beta...)
@printf("prediction %.10f %.10f\n", prediction...)

score = ForwardDiff.gradient(objective, beta)
@printf("max_abs_score %.3g\n", maximum(abs.(score)))
@assert maximum(abs.(score)) < 1e-7
@assert maximum(abs.(prediction - [1.6070231217, 6.0269527481])) < 1e-5
