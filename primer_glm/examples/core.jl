using LinearAlgebra, Printf
x=collect(range(-1.5,1.5,length=24))
g=repeat([0.,1.],12)
ybin=[0,1,0,0,1,0,1,0,0,1,1,0,1,1,0,1,1,0,1,1,1,0,1,1]
ycount=[1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7]
effort=repeat([1.,2.,1.5],8)
ygauss=4 .+ 0.7 .* x .+ 0.4 .* g .+ repeat([-.3,.2,.1,-.2],6)
ygamma=exp.(.5 .+ 0.3 .* x .+ 0.2 .* g).*repeat([.7,1.2,.9,1.3],6)
X = hcat(ones(length(x)), x, g)
P = [1. -.7 0.; 1. .8 1.]
prediction_effort = [1.3, 2.1]

function fit(y, family, training_offset)
    beta = zeros(size(X, 2))
    for _ in 1:200
        eta = X * beta + training_offset
        # Inverse-link derivative and variance at unit dispersion.
        if family == "gaussian"
            mu = eta
            derivative = variance = ones(length(x))
        elseif family == "binomial"
            mu = 1 ./ (1 .+ exp.(-eta))
            derivative = variance = mu .* (1 .- mu)
        elseif family == "poisson"
            mu = exp.(eta)
            derivative = variance = mu
        else  # Gamma with log link
            mu = exp.(eta)
            derivative = mu
            variance = mu .^ 2
        end

        # Broadcast one weight per row and remove the fixed offset.
        weight = derivative .^ 2 ./ variance
        adjusted = eta + (y - mu) ./ derivative - training_offset
        updated = (X' * (weight .* X)) \ (X' * (weight .* adjusted))
        if maximum(abs.(updated - beta)) < 1e-12
            return updated
        end
        beta = updated
    end
    error("$family did not converge")
end

responses = [("gaussian", ygauss), ("binomial", ybin),
             ("poisson", ycount), ("gamma", ygamma)]
predictions = Dict{String, Vector{Float64}}()
for (family, y) in responses
    training_offset = family == "poisson" ? log.(effort) : zeros(length(x))
    beta = fit(y, family, training_offset)

    # New visit effort is separate from training effort.
    prediction_offset = family == "poisson" ? log.(prediction_effort) : zeros(size(P, 1))
    eta = P * beta + prediction_offset
    if family == "gaussian"
        prediction = eta
    elseif family == "binomial"
        prediction = 1 ./ (1 .+ exp.(-eta))
    else
        prediction = exp.(eta)
    end
    predictions[family] = prediction
    @printf("%s response means %.10f %.10f\n", family, prediction...)
end

# Fixed-design benchmarks for the two original rows.
reference=Dict("gaussian"=>[3.41,4.96], "binomial"=>[.5602052091,.6537850817], "poisson"=>[1.5197656922,5.8214687823], "gamma"=>[1.0600187949,3.2313426836])
for (family, expected) in reference
    @assert maximum(abs.(predictions[family] - expected)) < 1e-7
end
