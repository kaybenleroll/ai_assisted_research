stopifnot(getRversion() == "4.5.3",
          packageVersion("glmnet") == "4.1-10",
          packageVersion("nleqslv") == "3.3.7",
          packageVersion("deSolve") == "1.42")

# Compare the Gaussian ridge coefficients with the normal equations.
A <- rbind(diag(2), diag(2))
b <- c(3, -2, 3, -2)
mu <- 1
scale <- sqrt(mean(b^2))
lambda <- mu / nrow(A)
fit <- glmnet::glmnet(A, b / scale, alpha = 0, intercept = FALSE,
                      standardize = FALSE, lambda = c(2 * lambda, lambda),
                      thresh = 1e-12)
beta <- scale * as.numeric(coef(fit, s = lambda))[-1]
expected <- solve(crossprod(A) + mu * diag(ncol(A)), crossprod(A, b))
stopifnot(max(abs(beta - expected)) < 1e-7)

# Limit the iteration budget and check that the failed solve is visible.
root <- nleqslv::nleqslv(1, function(x) x^2 - 2, control = list(maxit = 1))
stopifnot(root$termcd == 4, abs(root$fvec) > 1e-8)

times <- seq(0, 1, length.out = 5)
out <- deSolve::ode(y = c(y = 1), times = times, func = function(t, y, parms) {
  list(-2 * y)
}, parms = NULL, method = "lsoda", rtol = 1e-8, atol = 1e-10)
stopifnot(attr(out, "istate")[1] == 2, identical(out[, "time"], times),
          abs(out[nrow(out), "y"] - exp(-2)) < 1e-7)
message("R solver probe passed for ridge, iteration limit and ODE endpoint.")
