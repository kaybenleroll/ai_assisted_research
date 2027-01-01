using LinearAlgebra
import Arpack, DifferentialEquations, GLM, Interpolations, Lasso
import LsqFit, NLsolve, Optim, QuadGK, Roots

@assert VERSION == v"1.12.7"
@assert pkgversion(Arpack) == v"0.5.4"
@assert pkgversion(DifferentialEquations) == v"8.1.2"
@assert pkgversion(GLM) == v"1.9.5"
@assert pkgversion(Interpolations) == v"0.16.3"
@assert pkgversion(Lasso) == v"0.7.5"
@assert pkgversion(LsqFit) == v"0.16.1"
@assert pkgversion(NLsolve) == v"5.0.2"
@assert pkgversion(Optim) == v"2.3.2"
@assert pkgversion(QuadGK) == v"2.11.4"
@assert pkgversion(Roots) == v"3.0.19"

const listings = only(ARGS)

# Isolate each published block. The regularisation and optimiser comparisons
# need external inputs. The Roots comparison reuses the earlier bisection block.
function check(validate, name; inputs=nothing, prerequisite=nothing, mapexpr=identity)
    println("Checking ", name)
    scope = Module(gensym(name))
    if inputs !== nothing
        Core.eval(scope, inputs)
    end
    if prerequisite !== nothing
        Base.include(scope, joinpath(listings, "$prerequisite.jl"))
    end
    Base.include(mapexpr, scope, joinpath(listings, "$name.jl"))
    # Julia 1.12 makes the included bindings visible to the latest world only.
    Base.invokelatest(validate, scope)
end

check(:nlsolve) do m
    # From x² + y² = 4 and xy = 1, the sum is √6 and the difference is ±√2.
    root = [(sqrt(6) - sqrt(2)) / 2, (sqrt(6) + sqrt(2)) / 2]
    @assert m.result.zero ≈ root
    other = NLsolve.nlsolve(m.F!, reverse(m.x0))
    @assert NLsolve.converged(other) && other.zero ≈ reverse(root)
    x, y = other.zero
    @assert hypot(x^2 + y^2 - 4, x*y - 1) <= 1e-8
end

check(:arpack) do m
    @assert m.F.values ≈ [3 - sqrt(3), 3, 3 + sqrt(3)]
    @assert norm(m.A * m.F.vectors - m.F.vectors * Diagonal(m.F.values)) < 1e-12
    @assert sort(imag.(m.G.values)) ≈ [-1, 1] && iszero(real.(m.G.values))
    @assert sort(real.(m.vals)) ≈ collect(996:1000)
    @assert norm(m.A_sparse * m.vecs - m.vecs * Diagonal(m.vals)) < 1e-6
end

check(:interpolation) do m
    @assert m.itp_linear.(m.x) ≈ m.y && m.itp_cubic.(m.x) ≈ m.y
    for (i, point) in enumerate(m.xq)
        left = searchsortedlast(m.x, point)
        fraction = (point - m.x[left]) / step(m.x)
        @assert m.linear_vals[i] ≈ (1 - fraction) * m.y[left] + fraction * m.y[left+1]
    end
    @assert maximum(abs, m.cubic_vals - sin.(m.xq)) < 3e-4
end

# Integrated Taylor series for exp(-x²) on [0, 1]. The first omitted
# term bounds the error well below Float64 precision.
const gaussian = sum((-1)^k / (factorial(k) * (2k + 1)) for k in 0:18)

check(:quadgk) do m
    @assert abs(m.val - gaussian) < 1e-13
    @assert abs(m.trapezoid(m.f, 0.0, 1.0, 1000) - gaussian) < 1e-7
    @assert m.trapezoid(x -> x^2, 0.0, 2.0, 4) == 2.75
    @assert first(QuadGK.quadgk(x -> x^2, 0.0, 2.0)) ≈ 8/3
end

check(:decay) do m
    @assert abs(m.endpoint - exp(-2)) < 1e-8
    @assert maximum(abs, getindex.(m.sol.u, 1) - exp.(-2 .* m.sol.t)) < 1e-8
    sol = DifferentialEquations.solve(
        DifferentialEquations.ODEProblem(m.f!, [3.0], (0.0, 0.5)),
        DifferentialEquations.Tsit5(); reltol=1e-8, abstol=1e-10)
    @assert DifferentialEquations.SciMLBase.successful_retcode(sol)
    @assert sol.t[end] == 0.5 && abs(only(sol.u[end]) - 3exp(-1)) < 1e-8
end

# The two published assignments use the same name. Keep each result as
# it is produced so both optimisers can be checked against Hx = b.
let results = []
    function capture(expr)
        if expr isa Expr && expr.head == :(=) && expr.args[1] == :result
            return :($expr; push!($results, result))
        end
        return expr
    end
    inputs = quote
        using LinearAlgebra
        H = [4.0 1.0; 1.0 2.0]
        b = [2.0, -3.0]
        f(x) = dot(x, H * x) / 2 - dot(b, x)
        grad_f!(g, x) = (g .= H * x - b)
        x0 = [0.0, 0.0]
    end
    check(:optim; inputs, mapexpr=capture) do m
        @assert length(results) == 2
        @assert results[1].method isa Optim.BFGS
        @assert results[2].method isa Optim.LBFGS
        expected = m.H \ m.b
        for result in results
            @assert Optim.converged(result)
            @assert Optim.minimizer(result) ≈ expected
            @assert Optim.minimum(result) ≈ -dot(m.b, expected) / 2
        end
    end
end

check(:lsqfit) do m
    @assert m.fit.converged
    a, b = m.coef(m.fit)
    decay = exp.(-b .* m.t)
    residual = a .* decay - m.y
    # The residual must be orthogonal to both columns of the analytic Jacobian.
    @assert abs(dot(decay, residual)) < 1e-5
    @assert abs(dot(-a .* m.t .* decay, residual)) < 1e-5
    @assert norm(residual) < norm(m.model(m.t, m.p0) - m.y)
    synthetic = 4 .* exp.(-0.3 .* m.t)
    fit = LsqFit.curve_fit(m.model, m.t, synthetic, m.p0)
    @assert fit.converged && LsqFit.coef(fit) ≈ [4, 0.3]
end

for (mu, expected) in [(1.0, [2.75, -1.75]), (4.0, [2.0, -1.0])]
    inputs = quote
        A = [1.0 0.0; 0.0 1.0; 1.0 0.0; 0.0 1.0]
        b = [3.0, -2.0, 3.0, -2.0]
        mu = $mu
    end
    check(:lasso; inputs) do m
        @assert m.largest_lambda ≈ 1.5
        @assert norm(m.largest_coefficients, Inf) < 1e-10
        @assert m.requested_lambda == mu / 8
        @assert m.x_lasso ≈ expected
        # Both coefficients are active. Check stationarity for the stated
        # unnormalised objective ||Ax-b||² + μ||x||₁.
        gradient = 2 * m.A' * (m.A * m.x_lasso - m.b) + mu * sign.(m.x_lasso)
        @assert norm(gradient, Inf) < 1e-8
    end
end

check(:roots; prerequisite=:bisection) do m
    @assert abs(m.root_loop - cbrt(2)) < 1e-12
    @assert abs(m.root_library^3 - 2) < 1e-12
    @assert abs(m.bisection(x -> x^2 - 3, 0.0, 2.0) - sqrt(3)) < 1e-12
    @assert Roots.find_zero(x -> x^2 - 3, (0.0, 2.0)) ≈ sqrt(3)
end

# The study prints its local reference, error ratios and extrapolation.
# Capture those outputs so a change to the published calculation is tested.
let output = mktemp() do _, io
        redirect_stdout(io) do
            Base.include(Module(gensym(:richardson)), joinpath(listings, "richardson.jl"))
        end
        seekstart(io)
        read(io, String)
    end
    print(output)
    reference = match(r"Reference: (\S+);", output)
    @assert abs(parse(Float64, reference[1]) - gaussian) < 1e-14
    rows = [split(line) for line in split(output, '\n') if occursin(r"^\s*0\.\d+\s", line)]
    @assert length(rows) == 5
    @assert all(row -> abs(parse(Float64, row[4]) - 4) < 0.01, rows[2:end])
    extrapolation = match(r"Richardson extrapolation: (\S+)", output)
    @assert abs(parse(Float64, extrapolation[1]) - gaussian) < 1e-13
end

check(:inverse) do m
    @assert Optim.converged(m.result)
    k = only(Optim.minimizer(m.result))
    @assert abs(k - m.true_k) < 0.1
    @assert maximum(abs, m.y_clean - 2 .* exp.(-m.true_k .* m.obs_t)) < 1e-7
    @assert maximum(abs, m.tight - m.fitted) < 1e-7
    # Check the fitted parameter against the exact exponential model with
    # the actual noisy observations, independently of numerical ODE solves.
    predicted = 2 .* exp.(-k .* m.obs_t)
    residual = predicted - m.y_obs
    @assert maximum(abs, m.fitted - predicted) < 1e-7
    @assert abs(dot(m.obs_t .* predicted, residual)) < 1e-6
    @assert norm(residual) < norm(2 .* exp.(-0.5 .* m.obs_t) - m.y_obs)
    times = collect(0.0:0.25:4.0)
    @assert maximum(abs, m.make_solution(1.2, times) - 2 .* exp.(-1.2 .* times)) < 1e-7
end

println("Julia solver probe passed.")
