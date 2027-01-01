# R01/R03/R04: independent teaching calculations, fixed inputs; no checkout writes.
options(digits=10, width=150)
# Same 342 penguins as the existing real example; species-only model is descriptive.
p<-read.csv('data/penguins.csv',na.strings='NA')
p$species<-factor(p$species,levels=c('Adelie','Chinstrap','Gentoo'))
d<-p[complete.cases(p[c('body_mass_g','species')]),]
stopifnot(nrow(d)==342)
g<-lm(body_mass_g~species,data=d)
new<-data.frame(species=factor('Adelie',levels=levels(d$species)))
ci<-predict(g,new,interval='confidence',level=.95)
pi<-predict(g,new,interval='prediction',level=.95)
cat('penguin mean interval',ci,'future interval',pi,'residual df',df.residual(g),'\n')
stopifnot(pi[1,'lwr']<ci[1,'lwr'],pi[1,'upr']>ci[1,'upr'])
# Gaussian likelihood ratio compares ML variance separately under both models.
g0 <- lm(body_mass_g ~ 1, data = d)
llr <- 2 * as.numeric(logLik(g) - logLik(g0))
df <- attr(logLik(g), "df") - attr(logLik(g0), "df")
pval <- pchisq(llr, df, lower.tail = FALSE)
cat('penguin nested LR',llr,'df',df,'p',pval,'n same',nobs(g),nobs(g0),'\n')
stopifnot(nobs(g)==nobs(g0),df==2,llr>0,pval<.01)
# With these four groups the fitted habitat contrasts differ by x on both scales.
# Fixed input records carry their own keys through a row permutation.
cells <- data.frame(
  habitat = c(0, 0, 1, 1), x = c(0, 1, 0, 1),
  success = c(20, 40, 55, 85), trials = 100
)
cells$failure <- cells$trials - cells$success
stopifnot(!anyDuplicated(cells[c("habitat", "x")]), nrow(cells) == 4)
mi <- glm(cbind(success, failure) ~ x * habitat, family = binomial(), data = cells)
V <- vcov(mi)
b <- coef(mi)
cells$prob <- predict(mi, cells, type = "response")

# Habitat 1 minus habitat 0 at the same x.
contrast <- function(value) {
  with(cells, prob[habitat == 1 & x == value] -
              prob[habitat == 0 & x == value])
}
diff0 <- contrast(0)
diff1 <- contrast(1)
did <- diff1 - diff0
vh <- V["habitat", "habitat"]
vint <- V["x:habitat", "x:habitat"]
covhi <- V["habitat", "x:habitat"]
varcontrast <- vh + vint + 2 * covhi

print(cells)
print(b)
print(c(covariance = covhi, logodds_x0 = unname(b["habitat"]),
        logodds_x1 = unname(b["habitat"] + b["x:habitat"]),
        variance_x1 = varcontrast, ignoring_covariance = vh + vint))
print(c(habitat_x0 = diff0, habitat_x1 = diff1, difference_in_differences = did))
stopifnot(max(abs(cells$prob - cells$success / cells$trials)) < 1e-8,
          abs(covhi) > 1e-4, varcontrast > 0)

# Quasi-complete separation in the 20-row penalty example.
# At x = 0 we see 4 successes in 10, and at x = 1 all 10 succeed.
# The four-row IRLS calculation has the same pattern with different counts.
x<-c(rep(0,10),rep(1,10)); y<-c(0,0,0,0,0,0,1,1,1,1,rep(1,10)); X<-cbind(1,x)
# Fit for finite iteration limits to expose drift; no claim of finite MLE.
fit15<-suppressWarnings(glm(y~x,family=binomial(),control=glm.control(maxit=15)))
fit25<-suppressWarnings(glm(y~x,family=binomial(),control=glm.control(maxit=25)))
penfit <- function(lambda) {
  objective <- function(b) {
    eta <- drop(X %*% b)
    sum(log1p(exp(eta)) - y * eta) + lambda * sum(b * b) / 2
  }
  optim(c(0, 0), objective, method = "BFGS", control = list(reltol = 1e-12))
}
penalties <- c(.25, 1, 4)
fits <- lapply(penalties, penfit)
cat('separated unpenalised coef iter15',coef(fit15),'iter25',coef(fit25),'fitted probabilities',predict(fit25,newdata=data.frame(x=c(0,1)),type='response'),'\n')
for (i in seq_along(penalties)) {
  fit <- fits[[i]]
  probability <- plogis(drop(cbind(1, c(0, 1)) %*% fit$par))
  cat("penalty", penalties[i], "coef", fit$par, "probabilities", probability,
      "objective convergence", fit$convergence, "\n")
}
stopifnot(coef(fit25)[2]>coef(fit15)[2]+2,all(vapply(fits,function(o)o$convergence==0,logical(1))))

# Gamma simulation: known log-linear mean, shape 4; fixed train/test split.
set.seed(222468)
n <- 400
x <- runif(n, -1, 1)
true_mu <- exp(1 + 1.1 * x)
y <- rgamma(n, shape = 4, scale = true_mu / 4)
train <- data.frame(x = x[1:250], y = y[1:250])
test <- data.frame(x = x[251:n], y = y[251:n])

m0 <- glm(y ~ 1, family = Gamma(link = "log"), data = train)
m1 <- glm(y ~ x, family = Gamma(link = "log"), data = train)
stopifnot(m0$converged, m1$converged)

# Both models face the same observations. These limits include outcome variation.
score <- function(model) {
  mu <- predict(model, newdata = test, type = "response")
  shape <- 1 / summary(model)$dispersion
  lower <- qgamma(.025, shape = shape, scale = mu / shape)
  upper <- qgamma(.975, shape = shape, scale = mu / shape)
  c(neglog = -mean(dgamma(test$y, shape, scale = mu / shape, log = TRUE)),
    coverage = mean(test$y >= lower & test$y <= upper),
    mae = mean(abs(test$y - mu)))
}
groups <- function(model) {
  mu <- predict(model, newdata = test, type = "response")
  tapply(test$y - mu, test$x > 0, mean)
}
for (model in list(m0, m1)) {
  print(coef(model))
  print(c(dispersion = summary(model)$dispersion, score(model)))
  print(groups(model))  # FALSE for x <= 0, TRUE for x > 0.
}

# Regenerate the training responses, then refit the mean and dispersion.
set.seed(222469)
B <- 500
fitted_mu <- fitted(m1)
shape <- 1 / summary(m1)$dispersion
target <- data.frame(x = .8)
future <- means <- rep(NA_real_, B)
for (i in seq_len(B)) {
  sim <- train
  sim$y <- rgamma(nrow(sim), shape = shape, scale = fitted_mu / shape)
  refit <- glm(y ~ x, family = Gamma(link = "log"), data = sim)
  if (refit$converged) {
    means[i] <- predict(refit, newdata = target, type = "response")
    # Only the future observation adds a new Gamma draw.
    refit_shape <- 1 / summary(refit)$dispersion
    future[i] <- rgamma(1, shape = refit_shape, scale = means[i] / refit_shape)
  }
}
failed <- sum(is.na(future))
mean_interval <- quantile(means, c(.025, .975), na.rm = TRUE)
future_interval <- quantile(future, c(.025, .975), na.rm = TRUE)
print(c(failures = failed, fitted_mean = predict(m1, target, type = "response")))
print(rbind(mean = mean_interval, future = future_interval))
stopifnot(failed == 0, score(m1)["neglog"] < score(m0)["neglog"],
          all(is.finite(future)), diff(future_interval) > diff(mean_interval))
