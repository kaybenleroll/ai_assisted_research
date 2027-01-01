h = 1.0e-3             # gap (m)
width = 20.0e-3        # width (m)
channel_length = 0.20  # length (m)
mu = 1.0e-3            # dynamic viscosity (Pa s)
rho = 1000.0           # density (kg/m³)
mean_speed = 0.020     # mean speed (m/s)

re = rho * mean_speed * h / mu
pressure_drop = 12.0 * mu * channel_length * mean_speed / h^2
flow_rate = mean_speed * width * h
println("Re_h=$(re) pressure_drop_pa=$(pressure_drop) ",
        "flow_rate_m3_s=$(flow_rate)")

# Check the original channel.
@assert isapprox(re, 20.0; rtol=1e-12)
@assert isapprox(pressure_drop, 48.0; rtol=1e-12)
@assert isapprox(flow_rate, 4.0e-7; rtol=1e-12)
