options(digits=6)
# Independent NB2 counts, same generation as the primer
# disjoint random holdout.
set.seed(46705)
n <- 400
x <- runif(n, -1, 1)
effort <- runif(n, .5, 2)
y <- rnbinom(n, mu = effort * exp(.4 + .7 * x), size = 2)
d <- data.frame(y, x, effort)
set.seed(45)
test <- sample(n, 100)
tr <- d[-test, ]
te <- d[test, ]

p<-glm(y~x+offset(log(effort)),poisson,data=tr)
nb<-MASS::glm.nb(y~x+offset(log(effort)),data=tr)
mp<-predict(p,te,type='response')
mn<-predict(nb,te,type='response')
threshold <- 5
set.seed(991)
sim <- function(kind) replicate(3000, {
  v <- if (kind == "p") rpois(nrow(te), mp) else rnbinom(nrow(te), mu = mn, size = nb$theta)
  c(zeros = sum(v == 0), tail = sum(v >= threshold))
})
a<-sim('p')
b<-sim('n')
print(c(zeros = sum(te$y == 0), tail = sum(te$y >= threshold), threshold = threshold))
# Keep the model names with the simulated zero and tail quantiles.
probs <- c(.025, .5, .975)
print(list(Poisson = apply(a, 1, quantile, probs = probs),
           NB2 = apply(b, 1, quantile, probs = probs)))
poisson_score <- mean(dpois(te$y, mp, log = TRUE))
nb_score <- mean(dnbinom(te$y, mu = mn, size = nb$theta, log = TRUE))
print(c(poisson_score = poisson_score, nb_score = nb_score, shape = nb$theta))
stopifnot(nb$converged, is.finite(nb$theta), nb_score > poisson_score)
# Existing eight-site GLMM, fit by numerical integration
# hold sites 7-8 out.
set.seed(467)
x<-rep(seq(-1.5,1.5,length.out=12),8)
group<-rep(1:8,each=12)
latent<-rep(c(-.7,-.5,-.3,-.1,.1,.3,.5,.7),each=12)
y<-rpois(length(x),exp(.45+.35*x+latent))
# Sum conditional visit log probabilities before integrating a shared site effect.
site_log_density <- function(par, k, v) {
  idx <- group == k
  mu <- exp(par[1] + par[2] * x[idx] + v)
  sum(dpois(y[idx], mu, log = TRUE)) + dnorm(v, 0, exp(par[3]), log = TRUE)
}
llsite <- function(par, k, tol = 1e-8) {
  sig <- exp(par[3])
  li <- function(v) site_log_density(par, k, v)
  mode <- optimize(function(v) -li(v), c(-10 * sig, 10 * sig))$minimum
  sc <- li(mode)
  integrand <- function(v) exp(vapply(v, li, numeric(1)) - sc)
  sc + log(integrate(integrand, -Inf, Inf, rel.tol = tol)$value)
}
fitg <- function(ids) {
  training <- group %in% ids
  p <- glm(y[training] ~ x[training], poisson)
  objective <- function(par) -sum(vapply(ids, function(k) llsite(par, k), numeric(1)))
  optim(c(coef(p), log(.4)), objective, method = "BFGS",
        control = list(maxit = 300, reltol = 1e-9))
}
f <- fitg(1:8)
h <- fitg(1:6)
stopifnot(f$convergence == 0, h$convergence == 0)

# The full fit supplies a conditional distribution for observed site 1.
par <- f$par
sig <- exp(par[3])
lp <- function(v) site_log_density(par, 1, v)
mode <- optimize(function(v) -lp(v), c(-5, 5))$minimum
grid <- seq(-4, 4, length.out = 16001)
w <- exp(vapply(grid, lp, numeric(1)) - lp(mode))
w <- w / sum(w)
qgrid <- function(p) grid[which(cumsum(w) >= p)[1]]

# Each draw supplies one site effect, then a separate future count.
set.seed(123)
b1 <- sample(grid, 100000, replace = TRUE, prob = w)
knownmu <- exp(par[1] + b1)
knowny <- rpois(length(b1), knownmu)
new_effect <- rnorm(length(b1), 0, sig)
newy <- rpois(length(b1), exp(par[1] + new_effect))
print(c(site1_mode = mode, mean = sum(grid * w), lower = qgrid(.025), upper = qgrid(.975)))
print(c(conditional_mean = mean(knownmu), quantile(knowny, c(.025, .975))))
print(c(new_site_mean = exp(par[1] + sig^2 / 2), quantile(newy, c(.025, .975))))

# Score both untouched sites jointly using only the training fit.
gd <- data.frame(y, x, group)
pp <- glm(y ~ x, poisson, data = gd[gd$group <= 6, ])
held <- gd[gd$group > 6, ]
base <- sum(dpois(held$y, predict(pp, held, type = "response"), log = TRUE))
mixed <- sum(vapply(7:8, function(k) llsite(h$par, k), numeric(1)))
print(c(Poisson = base, mixed = mixed, sigma = exp(h$par[3])))
stopifnot(abs(sum(w) - 1) < 1e-10, all(is.finite(c(base, mixed))))

# Near duplicate gradients: held-out blocks in independent synthetic rows.
set.seed(46710)
N<-500
x<-runif(N,-2,2)
w<-x+rnorm(N,0,.04)
block<-sample(rep(1:5,length.out=N))
y<-rpois(N,exp(.5+.35*x+.45*sin(2*x)))
d<-data.frame(x,w,block,y)
tr<-d[d$block!=5,]
te<-d[d$block==5,]
two<-mgcv::gam(y~s(x,k=8)+s(w,k=8),family=poisson,method='REML',data=tr)
one<-mgcv::gam(y~s(x,k=8),family=poisson,method='REML',data=tr)
conc<-mgcv::concurvity(two,full=TRUE)
pred1<-predict(one,te,type='response')
pred2<-predict(two,te,type='response')
cat('GAM concurvity estimate x/w',conc['estimate','s(x)'],conc['estimate','s(w)'],'\n')
print(c(one_gradient = mean(dpois(te$y, pred1, log = TRUE)),
        two_gradients = mean(dpois(te$y, pred2, log = TRUE)),
        mean_abs_prediction_difference = mean(abs(pred1 - pred2))))
stopifnot(conc['estimate','s(x)']>.9,all(is.finite(pred1)),all(is.finite(pred2)))
# Intercept-only zero inflation/hurdle, independently held out from existing sample.
set.seed(468)
raw <- rpois(300, 2)
z <- ifelse(runif(300) < .3, 0, raw)
set.seed(46)
ti <- sample(300, 100)
train <- z[-ti]
test <- z[ti]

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

zobj <- function(p) -sum(zip_log_prob(train, plogis(p[1]), exp(p[2])))
hobj <- function(p) -sum(hurdle_log_prob(train, plogis(p[1]), exp(p[2])))
zi <- optim(c(-1, .5), zobj, method = "BFGS")
hu <- optim(c(-1, .5), hobj, method = "BFGS")
pi_zero <- plogis(zi$par[1])
mu <- exp(zi$par[2])
p_zero <- plogis(hu$par[1])
hm <- exp(hu$par[2])
pm <- mean(train)
print(c(zi_convergence = zi$convergence, hurdle_convergence = hu$convergence,
        pi_zero = pi_zero, p_zero = p_zero))
stopifnot(zi$convergence == 0, hu$convergence == 0)

set.seed(998)
B <- 3000
draw <- function(kind) {
  n <- length(test)
  if (kind == "pois") return(rpois(n, pm))
  if (kind == "zi") return(ifelse(runif(n) < pi_zero, 0, rpois(n, mu)))
  # Restrict the base CDF to positive counts before adding hurdle zeros.
  positive <- qpois(runif(n, min = exp(-hm), max = 1), hm)
  ifelse(runif(n) < p_zero, 0, positive)
}
summ <- function(v) c(zeros = sum(v == 0), tail = sum(v >= 5), mean = mean(v))
print(summ(test))
for (kind in c("pois", "zi", "hurdle")) {
  simulations <- replicate(B, summ(draw(kind)))
  print(kind)
  print(t(apply(simulations, 1, quantile, c(.025, .5, .975))))
}
lzip <- zip_log_prob(test, pi_zero, mu)
lh <- hurdle_log_prob(test, p_zero, hm)
print(c(Poisson = mean(dpois(test, pm, log = TRUE)), mixture = mean(lzip),
        hurdle = mean(lh)))
stopifnot(max(abs(lzip - lh)) < .001)

# Analytic Poisson rate and independent-site rate heterogeneity failure.
counts <- c(0, 0, 0, 0, 0, 0, 0, 3, 4, 5, 7, 9)
N <- length(counts)
S <- sum(counts)
prior_shape <- 2
prior_rate <- 1
shape <- prior_shape + S
rate <- prior_rate + N
tails <- c(.025, .975)
credible <- qgamma(tails, shape, rate = rate)
predictive <- qnbinom(tails, size = shape, prob = rate / (rate + 1))
print(c(shape = shape, rate = rate, mean = shape / rate, MLE = mean(counts),
        sensitivity = (10 + S) / (5 + N)))
print(rbind(mean_rate = credible, future_count = predictive))

# Each replicate draws one common rate for all N independent counts.
set.seed(700)
repcheck <- function(shape, rate, B = 30000) {
  lambda <- rgamma(B, shape, rate = rate)
  yy <- matrix(rpois(B * N, rep(lambda, each = N)), nrow = N)
  cbind(total = colSums(yy), zeros = colSums(yy == 0), tail = colSums(yy >= 5))
}
prior_tight <- repcheck(2, 10)
prior <- repcheck(prior_shape, prior_rate)
post <- repcheck(shape, rate)
print(c(total = S, zeros = sum(counts == 0), tail = sum(counts >= 5)))
checks <- list(tight_prior = prior_tight, prior = prior, posterior = post)
for (name in names(checks)) {
  print(name)
  print(apply(checks[[name]], 2, quantile, c(.025, .5, .975)))
}

# Separate site rates conditional on a common mean. Integrating a shape-one
# Gamma rate at each site gives independent NB2 counts at that mean.
logpost <- function(lam) {
  sum(dnbinom(counts, mu = lam, size = 1, log = TRUE)) +
    dgamma(lam, prior_shape, rate = prior_rate, log = TRUE)
}
grid <- seq(.001, 12, length.out = 24000)
lw <- vapply(grid, logpost, numeric(1))
ww <- exp(lw - max(lw))
ww <- ww / sum(ww)
set.seed(701)
lam <- sample(grid, 30000, replace = TRUE, prob = ww)
yy <- matrix(rnbinom(N * length(lam), mu = rep(lam, each = N), size = 1), nrow = N)
repair <- cbind(total = colSums(yy), zeros = colSums(yy == 0), tail = colSums(yy >= 5))
print(c(repair_posterior_mean = sum(grid * ww)))
print(apply(repair, 2, quantile, c(.025, .5, .975)))

wide <- seq(.001, 20, by = .0005)
wl <- vapply(wide, logpost, numeric(1))
ww2 <- exp(wl - max(wl))
ww2 <- ww2 / sum(ww2)
difference <- abs(sum(grid * ww) - sum(wide * ww2))
print(c(wide_mean = sum(wide * ww2), difference = difference,
        mass_above_11 = sum(ww2[wide > 11])))
stopifnot(abs(sum(ww) - 1) < 1e-10,
          abs(sum(dnbinom(0:500, size = shape, prob = rate / (rate + 1))) - 1) < 1e-8,
          difference < 1e-4, sum(ww2[wide > 11]) < 1e-5)
