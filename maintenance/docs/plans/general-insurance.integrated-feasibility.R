# £000, calendar-year development, valuation 2024-12-31. Case estimates replace prior estimates.
claim <- function(id,occ,report,paydates,payments,estdates,estimates) list(id=id,occ=as.Date(occ),report=as.Date(report),payments=data.frame(date=as.Date(paydates),value=payments),estimates=data.frame(date=as.Date(estdates),value=estimates))
claims <- list(
 claim('A1','2022-03-01','2022-03-05',c('2022-06-01','2023-06-01','2024-06-01'),c(300,80,80),c('2022-12-01','2023-12-01','2024-12-01'),c(80,40,0)),
 claim('A2','2022-05-01','2022-05-05',c('2022-06-01','2023-06-01','2024-06-01'),c(100,20,20),c('2022-12-01','2023-12-01','2024-12-01'),c(20,10,0)),
 claim('B1','2023-03-01','2023-03-05',c('2023-06-01','2024-06-01'),c(200,80),c('2023-12-01','2024-12-01'),c(80,30)),
 claim('B2','2023-05-01','2023-05-05',c('2023-06-01','2024-06-01'),c(100,20),c('2023-12-01','2024-12-01'),c(20,10)),
 claim('C1','2024-03-01','2024-03-05','2024-06-01',400,'2024-12-01',100),
 claim('C2','2024-12-20','2025-01-10','2025-02-01',10,'2025-01-10',30))
# Synthetic clones preserve the stipulated aggregate; they are not empirical observations.
template <- claims[[5]]
clones <- lapply(1:100,function(i) { x <- template; x$id <- sprintf('C1-%03d',i); x$payments$value <- 4; x$estimates$value <- 1; x })
claims <- c(claims[1:4],clones,claims[6])
policies <- data.frame(count=c(500,500),start=as.Date(c('2025-01-01','2025-01-01')),end=as.Date(c('2026-01-01','2026-01-01')))
# Aggregate insured value (£000), not policy count; toy intensity times susceptibility.
# No policy limits; full reinstatement between events, including within a year.
hazard <- function(value) {
 stopifnot(value>=0)
 event_year <- c(2,3,4,4,5); intensity <- rep(.5,5); susceptibility <- c(.2,.6,.4,.4,.5)
 lapply(1:5,function(y) value*intensity[event_year==y]*susceptibility[event_year==y])
}
events <- hazard(1000)
stopifnot(isTRUE(all.equal(events,list(numeric(),100,300,c(200,200),250))))
recovery <- function(x) pmin(pmax(x-100,0),150)
calc <- function(claims,events,policies,event_ultimate=300) {
 snapshot <- function(claim, valuation) {
   if (claim$report>valuation) return(c(paid=0,case=0))
   p <- claim$payments; e <- claim$estimates
   relevant <- e[e$date<=valuation,,drop=FALSE]
   c(paid=sum(p$value[p$date<=valuation]),case=if(nrow(relevant)) tail(relevant$value,1) else 0)
 }
 stopifnot(!anyDuplicated(vapply(claims,function(x)x$id,character(1))))
 for (cl in claims) {
   stopifnot(cl$occ<=cl$report,all(cl$payments$date>=cl$report),all(cl$estimates$date>=cl$report),!is.unsorted(cl$payments$date,strictly=TRUE),!is.unsorted(cl$estimates$date,strictly=TRUE),all(cl$payments$value>=0),all(cl$estimates$value>=0))
 }
 tri <- lapply(2022:2024,function(ay) {
   do.call(rbind,lapply(ay:2024,function(y) {
     valuation <- as.Date(sprintf('%s-12-31',y))
     eligible <- Filter(function(cl) as.integer(format(cl$occ,'%Y'))==ay,claims)
     totals <- rowSums(vapply(eligible,snapshot,numeric(2),valuation=valuation))
     c(paid=totals['paid'],incurred=totals['paid']+totals['case']) |> unname() |> setNames(c('paid','incurred'))
   }))
 })
 factor <- function(j) { rows <- Filter(function(t) nrow(t)>j,tri); sum(vapply(rows,function(t)t[j+1,'incurred'],numeric(1)))/sum(vapply(rows,function(t)t[j,'incurred'],numeric(1))) }
 cdf <- factor(1)*factor(2); latest <- tri[[3]][1,]; ultimate <- latest['incurred']*cdf
 # Event allocation is stipulated within C1, not identified by the ledger.
 selected <- Filter(function(cl) startsWith(cl$id,'C1-') && cl$occ >= as.Date('2024-01-01') && cl$occ <= as.Date('2024-12-31') && cl$report <= as.Date('2024-12-31'),claims)
 stopifnot(length(selected)==100)
 allocations <- vapply(selected,function(cl) { x <- snapshot(cl,as.Date('2024-12-31')); stopifnot(x['paid']>=1,x['case']>=1); c(paid=1,case=1,ultimate=event_ultimate/100) },numeric(3))
 stopifnot(all(allocations['paid',]+allocations['case',]<=allocations['ultimate',]),sum(allocations['ultimate',])<=ultimate)
 historical <- recovery(event_ultimate); unpaid <- ultimate-latest['paid']; ibnr <- ultimate-latest['incurred']
 bf <- latest['incurred']+650*(1-1/cdf)
 exposure <- sum(policies$count*as.numeric(policies$end-policies$start)/365)
 gross <- vapply(events,sum,numeric(1)); ceded <- vapply(events,function(e)sum(recovery(e)),numeric(1)); net <- gross-ceded
 ordinary <- (ultimate-event_ultimate)*1.05; gross_premium <- (ordinary+mean(gross))/.7*1000/exposure; premium <- (ordinary+mean(net)+110)/.7*1000/exposure
 expected <- ordinary+mean(net)+110; increment <- max(net)-mean(net)
 opening <- 1000+historical-unpaid-300
 base <- 1000-unpaid+historical+premium*exposure/1000-.25*premium*exposure/1000-expected
 list(tri=tri,cdf=cdf,ultimate=unname(ultimate),ibnr=unname(ibnr),unpaid=unname(unpaid),historical=historical,net_unpaid=unname(unpaid-historical),bf=unname(bf),bf_unpaid=unname(bf-latest['paid']),exposure=exposure,gross=gross,ceded=ceded,net=net,gross_premium=unname(gross_premium),premium=unname(premium),opening=unname(opening),base=unname(base),stress=unname(base-increment),closing=unname(base-increment-300))
}
a <- calc(claims,events,policies)
stopifnot(isTRUE(all.equal(unname(a$tri[[1]]),matrix(c(400,500,600,500,550,600),3))),isTRUE(all.equal(unname(a$tri[[2]]),matrix(c(300,400,400,440),2))),isTRUE(all.equal(unname(a$tri[[3]]),matrix(c(400,500),1))))
stopifnot(isTRUE(all.equal(unlist(a[c('cdf','ultimate','ibnr','unpaid','historical','net_unpaid','bf','bf_unpaid','exposure','gross_premium','premium','opening','base','stress','closing')],use.names=FALSE),c(1.2,600,100,200,150,50,1825/3,625/3,1000,750,5350/7,650,13835/14,12575/14,8375/14))))
changed <- claims; for(i in 5:104) changed[[i]]$payments$value <- 4.1; b <- calc(changed,events,policies); stopifnot(abs(b$ultimate-a$ultimate-12)<1e-8,abs(b$premium-a$premium-18)<1e-8)
changed_events <- events; changed_events[[3]] <- 350; c <- calc(claims,changed_events,policies); stopifnot(abs(c$premium-a$premium-100/7)<1e-8,abs(c$gross_premium-a$gross_premium-100/7)<1e-8,identical(c$ceded,a$ceded),c$ultimate==a$ultimate)
changed <- claims; changed[[3]]$payments$value[2] <- 90; d <- calc(changed,events,policies); stopifnot(d$cdf != a$cdf,d$bf != a$bf)
e <- calc(claims,events,policies,240); stopifnot(e$historical==140,e$net_unpaid==60)
print(a); cat('Hand-derived assertions and four perturbations passed\n')

# Moving a B1 payment beyond valuation changes the development factor.
changed <- claims; changed[[3]]$payments$date[2] <- as.Date('2025-01-01'); f <- calc(changed,events,policies); stopifnot(f$cdf != a$cdf)
# An updated B1 case estimate changes the factor and BF result.
changed <- claims; changed[[3]]$estimates$value[2] <- 40; g <- calc(changed,events,policies); stopifnot(g$cdf != a$cdf,g$bf != a$bf)
# C2 is invisible at valuation; reporting and estimating it in 2024 changes the latest incurred.
changed <- claims; changed[[105]]$report <- as.Date('2024-12-21'); changed[[105]]$estimates$date <- as.Date('2024-12-22'); h <- calc(changed,events,policies); stopifnot(h$ultimate > a$ultimate)
cat('Dated payment, case and reporting perturbations passed; 100 synthetic event claims reconciled\n')

# Treaty attachment and exhaustion, including empty event year.
stopifnot(identical(as.numeric(recovery(c(0,100,101,250,300))),c(0,0,1,150,150)),a$gross[1]==0,a$ceded[1]==0)
# An event claim moved outside the valuation cohort must not leak into allocations.
changed <- claims; changed[[5]]$occ <- as.Date('2023-12-31')
stopifnot(inherits(try(calc(changed,events,policies),silent=TRUE),'try-error'))
cat('Treaty boundaries and out-of-cohort event rejection passed\n')

higher <- calc(claims,hazard(1100),policies)
stopifnot(isTRUE(all.equal(c(higher$gross_premium,higher$premium,max(higher$net)-mean(higher$net)),c(780,780,79))),higher$ultimate==a$ultimate,higher$exposure==a$exposure)
cat('insured value +10%: gross/net indications 780/780, stress increment 79 (£000)\n')
