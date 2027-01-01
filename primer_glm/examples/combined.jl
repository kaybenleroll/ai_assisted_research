# Validate R-fitted held-out predictions, without refitting the model.
using Printf
lines=readlines("examples/combined-fixture.csv")
@assert length(lines)==5
# This pinned numeric CSV has a header and no quoted or missing fields.
fields = Tuple(Symbol.(split(lines[1], ',')))
rows = [NamedTuple{fields}(Tuple(parse.(Float64, split(line, ',')))) for line in lines[2:end]]
y = Int.([r.y for r in rows])
eta = [r.eta for r in rows]
first_row = first(rows)
theta, sigma, b = first_row.theta, first_row.sigma, first_row.conditional_b
@assert y == [0, 0, 1, 2] && theta > 0 && sigma > 0
@assert all(r.theta == theta && r.sigma == sigma && r.conditional_b == b &&
            r.joint_log_score == first_row.joint_log_score for r in rows)
conditional = exp.(eta .+ b)
integrated = exp.(eta .+ sigma^2 / 2)
function score(n)
 vals=Float64[]
 for i in 1:n
  z=-9+(i-.5)*18/n
  total=-z*z/2-log(2*pi)/2
  # All visits use the same site effect sigma*z on this node.
  for j in eachindex(y)
   mu=exp(eta[j]+sigma*z)
   # Rising factorial avoids any external special-functions package.
   comb=sum((log(theta+k) for k in 0:y[j]-1);init=0.0)-sum((log(k) for k in 1:y[j]);init=0.0)
   total+=comb+theta*log(theta/(theta+mu))+y[j]*log(mu/(theta+mu))
  end
  push!(vals,total)
 end
 a=maximum(vals)
 a+log(sum(exp.(vals.-a))*18/n)
end
lo,hi=score(1600),score(3200)
@printf("Conditional means %s; integrated means %s; joint log density %.10f\n",conditional,integrated,hi)
@assert maximum(abs.(conditional .- [r.conditional_mean for r in rows])) < 1e-10
@assert maximum(abs.(integrated .- [r.integrated_mean for r in rows])) < 1e-10
@assert abs(lo - hi) < 1e-7 && abs(hi - first_row.joint_log_score) < 1e-9

# Integrate conditional NB probabilities over one new site's normal effect.
function future_cdf(n, limit)
 out=zeros(81)
 for j in 1:n
  z=-limit+(j-.5)*2*limit/n
  w=exp(-z*z/2)/sqrt(2*pi)*2*limit/n
  mu = exp(eta[1] + sigma*z)
  p = theta / (theta + mu)
  mass = p^theta
  cumulative = 0.0
  # The zero count occupies index 1. Advance the NB mass one count at a time.
  for k in 0:80
   if k > 0
    mass *= ((theta + k - 1) / k) * (1 - p)
   end
   cumulative += mass
   out[k + 1] += w * cumulative
  end
 end
 out
end
f = future_cdf(3200, 9)
coarse = future_cdf(1600, 9)
wide = future_cdf(3200, 10)
quantiles = [findfirst(x -> x >= p, f) - 1 for p in (.025, .975)]
upper_cdf = f[quantiles[2] + 1]
@printf("Future count interval %s; F(upper) %.10f; remaining tail %.3g\n", quantiles, upper_cdf, 1-f[end])

@assert maximum(abs.(f .- coarse)) < 1e-7 && maximum(abs.(f .- wide)) < 1e-7
@assert abs(1 - f[end]) < 1e-10 && all(diff(f) .>= 0)
@assert quantiles == Int.([first_row.predictive_lower, first_row.predictive_upper])
@assert abs(upper_cdf - first_row.predictive_cdf_upper) < 1e-10
