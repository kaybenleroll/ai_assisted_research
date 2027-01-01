set.seed(467)
x <- rep(seq(-1.5, 1.5, length.out = 12), 8)
group <- rep(1:8, each = 12)
b <- rep(c(-.7, -.5, -.3, -.1, .1, .3, .5, .7), each = 12)
y <- rpois(length(x), exp(.45 + .35 * x + b))
d <- data.frame(x, group, y)
print(tapply(y, group, sum))

pois <- glm(y ~ x, family = poisson, data = d)
quasi <- glm(y ~ x, family = quasipoisson, data = d)
nb <- MASS::glm.nb(y ~ x, data = d)
difference <- max(abs(coef(pois) - coef(quasi)))
print(c(poisson_quasi_coef_maxdiff = difference,
        quasi_dispersion = summary(quasi)$dispersion, nb_theta = nb$theta))
stopifnot(difference < 1e-8, summary(quasi)$dispersion > 0, nb$theta > 0)

gam <- mgcv::gam(y ~ s(x, k = 6), family = poisson, method = "REML", data = d)
print(c(gam_edf = sum(gam$edf),
        prediction = predict(gam, data.frame(x = 0), type = "response")))
stopifnot(is.finite(gam$gcv.ubre))

# One latent intercept is shared by all visits to the site.
ll_group <- function(par, k, tolerance = 1e-7) {
  idx <- group == k
  sig <- exp(par[3])
  log_integrand <- function(v) {
    mean_count <- exp(par[1] + par[2] * x[idx] + v)
    sum(dpois(y[idx], mean_count, log = TRUE)) + dnorm(v, 0, sig, log = TRUE)
  }

  # Subtract the mode on the log scale before integrating.
  mode <- optimize(function(v) -log_integrand(v), c(-10 * sig, 10 * sig))$minimum
  scale <- log_integrand(mode)
  f <- function(u) exp(vapply(u, log_integrand, numeric(1)) - scale)
  scale + log(integrate(f, -Inf, Inf, rel.tol = tolerance)$value)
}
log_likelihood <- function(par, tolerance = 1e-7) {
  sum(vapply(unique(group), function(k) ll_group(par, k, tolerance), numeric(1)))
}

fit <- optim(c(coef(pois), log(.4)), function(par) -log_likelihood(par),
             method = "BFGS", control = list(maxit = 300, reltol = 1e-9))
sigma <- exp(fit$par[3])
conditional <- exp(fit$par[1])
marginal <- conditional * exp(sigma^2 / 2)
print(c(glmm_convergence = fit$convergence, conditional_mu0 = unname(conditional),
        marginal_mu0 = unname(marginal), sigma = unname(sigma)))
print(fit$par[1:2])

# Compare integration tolerances at the same fitted parameters.
coarse <- log_likelihood(fit$par, 1e-5)
fine <- log_likelihood(fit$par, 1e-9)
print(c(glmm_quadrature_loglik_difference = abs(coarse - fine)))
stopifnot(fit$convergence == 0, is.finite(fit$value), abs(coarse - fine) < 1e-5)

# Intercept-only mixture and hurdle likelihoods.
set.seed(468)
raw <- rpois(300, 2)
z <- ifelse(runif(300) < .3, 0, raw)

# The mixture has two ways to produce a zero.
zip_log_prob <- function(y, pi_zero, mu) {
  log_prob <- log1p(-pi_zero) + dpois(y, mu, log = TRUE)
  log_prob[y == 0] <- log(pi_zero + (1 - pi_zero) * exp(-mu))
  log_prob
}

# The hurdle puts all zeros in p_zero and normalises positive counts.
hurdle_log_prob <- function(y, p_zero, mu) {
  log_prob <- rep(log(p_zero), length(y))
  positive <- y > 0
  log_prob[positive] <- log1p(-p_zero) + dpois(y[positive], mu, log = TRUE) -
    log(-expm1(-mu))
  log_prob
}

zip_obj <- function(par) -sum(zip_log_prob(z, plogis(par[1]), exp(par[2])))
hur_obj <- function(par) -sum(hurdle_log_prob(z, plogis(par[1]), exp(par[2])))
zip <- optim(c(-1, .5), zip_obj, method = "BFGS")
hur <- optim(c(-1, .5), hur_obj, method = "BFGS")

pi_zero <- plogis(zip$par[1])
zip_mu <- exp(zip$par[2])
zip_zero <- pi_zero + (1 - pi_zero) * exp(-zip_mu)
zip_mean <- (1 - pi_zero) * zip_mu
p_zero <- plogis(hur$par[1])
hurdle_mu <- exp(hur$par[2])
positive_mean <- hurdle_mu / (-expm1(-hurdle_mu))
hurdle_mean <- (1 - p_zero) * positive_mean

print(c(zi_convergence = zip$convergence, hurdle_convergence = hur$convergence))
print(c(pi_zero = pi_zero, zip_mu = zip_mu, zip_zero = zip_zero,
        zip_mean = zip_mean, expected_at_least_five =
          length(z) * (1 - pi_zero) * ppois(4, zip_mu, lower.tail = FALSE)))
print(c(p_zero = p_zero, hurdle_mu = hurdle_mu, positive_mean = positive_mean,
        hurdle_mean = hurdle_mean))
print(c(observed_zero = mean(z == 0), observed_mean = mean(z),
        observed_tail = sum(z >= 5)))
stopifnot(zip$convergence == 0, hur$convergence == 0,
          zip_mean > 0, hurdle_mean > 0)

# Beta-binomial conjugate update, deterministic posterior numeric integration cross-check.
a <- 2
bb <- 2
successes <- 7
trials <- 10
posterior_shape <- a + successes
posterior_failures <- bb + trials - successes
postmean <- posterior_shape / (posterior_shape + posterior_failures)
intmean<-integrate(function(p) p*dbeta(p, posterior_shape, posterior_failures),0,1)$value
cat('bayes_posterior_mean',postmean,'quadrature_error',abs(postmean-intmean),'\n')
stopifnot(abs(postmean-intmean)<1e-9)
# Distinct categorical outcomes
# probability output uses fixed new observations.
set.seed(469)
N<-240
x2<-seq(-1.5,1.5,length.out=N)
z2<-rlogis(N)+.7*x2
ord<-ordered(cut(z2,c(-Inf,-.7,.7,Inf),labels=c('low','medium','high')))
od<-data.frame(x=x2,ord=ord)
ordfit<-MASS::polr(ord~x,data=od,Hess=TRUE,method='logistic')
ordinal_prob <- predict(ordfit, newdata = data.frame(x = 0), type = "probs")
print(ordinal_prob)
stopifnot(abs(sum(ordinal_prob) - 1) < 1e-8)
if (requireNamespace('nnet',quietly=TRUE)) {
 u<-runif(N)
 p1<-plogis(-.5+x2)*.55
 p2<-plogis(.4-x2)*.55
 caty<-factor(ifelse(u<p1,'A',ifelse(u<p1+p2,'B','C')))
 mm<-nnet::multinom(caty~x2,trace=FALSE)
 pr<-predict(mm,newdata=data.frame(x2=0),type='probs')
 cat('multinomial_convergence',mm$convergence,'prob',paste(round(pr,6),collapse=' '),'\n')
 stopifnot(mm$convergence==0,abs(sum(pr)-1)<1e-8)
} else stop('nnet required for the multinomial example')
# Logistic GLM posterior by direct two-dimensional grid quadrature, normal priors.
xb<-c(-2,-1.5,-1,-.5,0,.5,1,1.5,2,2.5)
yb<-c(0,1,0,0,1,0,1,1,0,1)
# Integrate the same prior and likelihood at different grid resolutions.
posterior_grid <- function(n) {
  grid <- seq(-6, 6, length.out = n)
  cells <- expand.grid(intercept = grid, slope = grid)
  log_weight <- vapply(seq_len(nrow(cells)), function(i) {
    beta <- unlist(cells[i, ], use.names = FALSE)
    eta <- beta[1] + beta[2] * xb
    sum(dbinom(yb, 1, plogis(eta), log = TRUE)) +
      sum(dnorm(beta, 0, 2, log = TRUE))
  }, numeric(1))

  weight <- exp(log_weight - max(log_weight))
  weight <- weight / sum(weight)
  c(predict_x1 = sum(weight * plogis(cells$intercept + cells$slope)),
    boundary_mass = sum(weight[abs(cells$intercept) > 5.5 | abs(cells$slope) > 5.5]))
}
main <- posterior_grid(241)
coarse <- posterior_grid(161)
fine <- posterior_grid(321)
print(rbind(main = main, coarse = coarse, fine = fine))
stopifnot(main["boundary_mass"] < .01,
          abs(coarse["predict_x1"] - fine["predict_x1"]) < 1e-4)
