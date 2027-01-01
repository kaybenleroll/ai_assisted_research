h <- 1.0e-3             # gap (m)
width <- 20.0e-3        # width (m)
channel_length <- 0.20  # length (m)
mu <- 1.0e-3            # dynamic viscosity (Pa s)
rho <- 1000.0           # density (kg/m³)
mean_speed <- 0.020     # mean speed (m/s)

re <- rho * mean_speed * h / mu
pressure_drop <- 12 * mu * channel_length * mean_speed / h^2
flow_rate <- mean_speed * width * h
cat(sprintf("Re_h=%.12g pressure_drop_pa=%.12g flow_rate_m3_s=%.12g\n",
            re, pressure_drop, flow_rate))

# Check the original channel.
stopifnot(isTRUE(all.equal(re, 20, tolerance = 1e-12)))
stopifnot(isTRUE(all.equal(pressure_drop, 48, tolerance = 1e-12)))
stopifnot(isTRUE(all.equal(flow_rate, 4.0e-7, tolerance = 1e-12)))
