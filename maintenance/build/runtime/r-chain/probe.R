suppressPackageStartupMessages(library(ChainLadder))
t <- matrix(c(100, 150, 180, 198, 120, 168, 193.2, NA,
              80, 120, NA, NA, 110, NA, NA, NA), nrow = 4, byrow = TRUE)
rownames(t) <- 2020:2023
colnames(t) <- c('12', '24', '36', '48')
m <- MackChainLadder(t, est.sigma = 'Mack')
stopifnot(all(abs(m$FullTriangle[, 4] - c(198, 212.52, 154.9132075, 207.3255094)) < 1e-6))
stopifnot(abs(as.numeric(m$Total.Mack.S.E) - 20.9556667) < 1e-5)
cat('Mack triangle probe passed; ODP process simulation is not tested.\n')
