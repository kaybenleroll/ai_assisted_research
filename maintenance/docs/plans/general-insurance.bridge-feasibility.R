bridge <- function(years, exposure=1000, historical_ultimate=600, historical_cat=300, trend=.05, retention=100, limit=150, treaty_premium=110, expense=.25, margin=.05) {
 stopifnot(length(years)>0, exposure>0, 1-(expense+margin)>1e-12, historical_cat>=0, historical_cat<=historical_ultimate, retention>=0, limit>=0, treaty_premium>=0, all(unlist(years)>=0))
 ordinary <- (historical_ultimate-historical_cat)*(1+trend)
 catloss <- mean(vapply(years,sum,numeric(1)))
 ceded <- mean(vapply(years,function(y) sum(pmin(pmax(y-retention,0),limit)),numeric(1)))
 unit <- 1000/exposure; load <- 1-expense-margin
 c(ordinary,catloss,ceded,(ordinary+catloss)*unit/load,(ordinary+catloss-ceded+treaty_premium)*unit/load)
}
years <- list(numeric(0),100,300,c(200,200),250)
a <- bridge(years)
stopifnot(isTRUE(all.equal(a,c(315,210,100,750,5350/7))))
years[[3]] <- 350; b <- bridge(years)
stopifnot(isTRUE(all.equal(b[2:3],c(220,100))), isTRUE(all.equal(b[4]-a[4],100/7)))
stopifnot(isTRUE(all.equal(b[5]-a[5],100/7)))
years[[3]] <- 300; d <- bridge(years,historical_cat=310)
stopifnot(isTRUE(all.equal(d[1],304.5)), isTRUE(all.equal(d[4]-a[4],-15)), isTRUE(all.equal(d[5]-a[5],-15)))
c <- bridge(years,treaty_premium=0)
stopifnot(isTRUE(all.equal(c[5]-a[5],-1100/7)),a[2]-a[3]==110)
cat('R ordinary/cat/ceded £000 and gross/net £:',a,'; perturbations passed\n')
