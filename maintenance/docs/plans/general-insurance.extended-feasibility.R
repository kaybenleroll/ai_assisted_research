# Independent arithmetic checks, £000; not an integrated R claims pipeline.
gross_unpaid <- 600-400; event_ultimate <- 300; historical_recovery <- min(max(event_ultimate-100,0),150); collected <- 0
net_unpaid <- gross_unpaid-(historical_recovery-collected)
bf <- 500+650*(1-1/1.2); bf_unpaid <- bf-400
stopifnot(isTRUE(all.equal(c(historical_recovery,net_unpaid,bf,bf_unpaid),c(150,50,1825/3,625/3))))
years <- list(numeric(0),100,300,c(200,200),250)
gross <- vapply(years,sum,numeric(1)); ceded <- vapply(years,function(y) sum(pmin(pmax(y-100,0),150)),numeric(1)); net <- gross-ceded
ordinary <- (600-300)*1.05; premium <- (ordinary+mean(net)+110)/.7
expected <- ordinary+mean(net)+110; increment <- max(net)-mean(net)
opening <- 1000+historical_recovery-gross_unpaid-300
base <- 1000-gross_unpaid+historical_recovery+premium-.25*premium-expected
stress <- base-increment; close <- stress-300
stopifnot(isTRUE(all.equal(c(premium,expected,increment,opening,base,stress,close),c(5350/7,535,90,650,13835/14,12575/14,8375/14))))
cat('R historical recovery/net unpaid, BF ultimate/unpaid:',historical_recovery,net_unpaid,bf,bf_unpaid,'; opening surplus, base/stress cash, closing surplus:',opening,base,stress,close,'\n')
