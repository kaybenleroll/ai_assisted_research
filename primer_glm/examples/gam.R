# Cubic truncated-power spline with an interior knot at x=0.
# Fixed ridge penalty demonstrates basis and penalisation; smoothing is not estimated.
x <- seq(-1.5,1.5,length.out=24)
y <- c(1,2,1,3,0,2,2,1,3,2,4,1,2,4,3,3,5,2,4,5,3,6,4,7)
knot <- 0
basis <- function(x) cbind(x^2, x^3, pmax(x - knot, 0)^3)
z <- basis(x)
X <- cbind(1, x, z)
# Leave the intercept and linear term unpenalised.
S <- diag(c(0, 0, 4, 4, 4))
objective <- function(b) {
  eta <- drop(X %*% b)
  sum(exp(eta) - y * eta) + drop(crossprod(b, S %*% b)) / 2
}

fit <- optim(rep(0,5),objective,method='BFGS',control=list(reltol=1e-13))
ref <- mgcv::gam(y~x+z, family=poisson(), paraPen=list(z=list(diag(4,3),sp=1)),method='REML')
testx <- c(-.7, .8)
prediction_design <- cbind(1, testx, basis(testx))
pred <- exp(drop(prediction_design %*% fit$par))
print(data.frame(x = testx, prediction = pred))
print(cbind(optim = fit$par, mgcv = coef(ref)))
stopifnot(fit$convergence == 0, max(abs(fit$par - coef(ref))) < 1e-5)
