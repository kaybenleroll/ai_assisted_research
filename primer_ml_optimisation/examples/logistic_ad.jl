"""Check AD derivatives of the primer's four-point logistic loss."""

using ForwardDiff
using Zygote
using LinearAlgebra
using Statistics

X = [1.0 0.0; 1.0 1.0; 1.0 2.0; 1.0 -1.0]
y = [0.0, 1.0, 1.0, 0.0]
λ = 0.1
θ = [0.2, -0.3]
v = [0.4, -0.2]

softplus(s) = s > 0 ? s + log1p(exp(-s)) : log1p(exp(s))
logits(t) = X * t
objective(t) = mean(softplus.((1 .- 2 .* y) .* logits(t))) + λ / 2 * dot(t, t)

function check(actual, expected, label; tolerance=1e-10)
    @assert all(isfinite, actual isa Number ? (actual,) : actual) "$label is non-finite"
    @assert isapprox(actual, expected; atol=tolerance, rtol=tolerance) "$label mismatch"
end

# The four rows are observations and the two columns are coefficients.
forward_gradient = ForwardDiff.gradient(objective, θ)
reverse_gradient = Zygote.gradient(objective, θ)[1]
probabilities = 1.0 ./ (1.0 .+ exp.(-logits(θ)))
expected_gradient = X' * (probabilities - y) / length(y) + λ * θ
check(forward_gradient, expected_gradient, "forward logistic gradient")
check(reverse_gradient, expected_gradient, "reverse logistic gradient")

jvp_logits = ForwardDiff.derivative(a -> logits(θ .+ a .* v), 0.0)
check(jvp_logits, X * v, "logit JVP"; tolerance=1e-12)

# Form the dense Hessian only as a reference for this two-parameter case.
actual_hvp = Zygote.hessian(objective, θ) * v

# X * v gives four logit changes. Apply one weight per observation,
# then use the transpose to return to the two coefficient directions.
weights = probabilities .* (1 .- probabilities)
expected_hvp = X' * (weights .* (X * v)) / length(y) + λ * v
check(actual_hvp, expected_hvp, "logistic Hessian-vector product")

# Compare both derivative products with centred differences.
h = 1e-5
directional_difference = (objective(θ .+ h .* v) - objective(θ .- h .* v)) / (2h)
check(dot(reverse_gradient, v), directional_difference, "directional finite difference")
gradient_difference = (
    ForwardDiff.gradient(objective, θ .+ h .* v) -
    ForwardDiff.gradient(objective, θ .- h .* v)
) / (2h)
check(actual_hvp, gradient_difference, "HVP finite difference")
println("AD gradient: ", reverse_gradient, " HVP: ", actual_hvp)
println("Logit JVP: ", jvp_logits)

# Check the scalar loss and its derivative separately.

@assert isapprox(softplus(-40.0), 4.248354255291589e-18; rtol=1e-14, atol=0)
@assert isfinite(softplus(1000.0)) && softplus(1000.0) == 1000.0
@assert ForwardDiff.derivative(softplus, 0.0) == 0.5
@assert Zygote.gradient(softplus, 0.0)[1] == 0.5
