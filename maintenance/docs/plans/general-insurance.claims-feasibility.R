claims <- data.frame(id=c('A1','A2','B1','B2','C1','C2'), occurrence=as.Date(c('2022-03-01','2022-05-01','2023-03-01','2023-05-01','2024-03-01','2024-12-20')), report=as.Date(c('2022-03-05','2022-05-05','2023-03-05','2023-05-05','2024-03-05','2025-01-10')))
pay <- data.frame(id=c(rep('A1',3),rep('A2',3),rep('B1',2),rep('B2',2),'C1','C2'), date=as.Date(c('2022-06-01','2023-06-01','2024-06-01','2022-06-01','2023-06-01','2024-06-01','2023-06-01','2024-06-01','2023-06-01','2024-06-01','2024-06-01','2025-02-01')), amount=c(300,80,80,100,20,20,200,80,100,20,400,10))
est <- data.frame(id=c(rep('A1',3),rep('A2',3),rep('B1',2),rep('B2',2),'C1','C2'), date=as.Date(c('2022-12-01','2023-12-01','2024-12-01','2022-12-01','2023-12-01','2024-12-01','2023-12-01','2024-12-01','2023-12-01','2024-12-01','2024-12-01','2025-01-10')), amount=c(80,40,0,20,10,0,80,30,20,10,100,30))
triangle <- function(claims,pay,est) {
 stopifnot(!anyDuplicated(claims$id), all(claims$occurrence<=claims$report))
 for (x in list(pay,est)) {
  ix <- match(x$id,claims$id)
  stopifnot(!anyNA(ix), all(x$date>=claims$report[ix]), all(x$amount>=0), !anyDuplicated(x[c('id','date')]))
 }
 rows <- list()
 for (ay in 2022:2024) for (year in ay:2024) {
  v <- as.Date(sprintf('%d-12-31',year))
  ids <- claims$id[format(claims$occurrence,'%Y')==as.character(ay) & claims$report<=v]
  p <- sum(pay$amount[pay$id %in% ids & pay$date<=v]); outstanding <- 0
  for (id in ids) { x <- est[est$id==id & est$date<=v,]; if (nrow(x)) outstanding <- outstanding+x$amount[which.max(x$date)] }
  rows[[length(rows)+1]] <- c(ay,year,p,p+outstanding)
 }
 do.call(rbind,rows)
}
target <- rbind(c(2022,2022,400,500),c(2022,2023,500,550),c(2022,2024,600,600),c(2023,2023,300,400),c(2023,2024,400,440),c(2024,2024,400,500))
stopifnot(all(triangle(claims,pay,est)==target))
bad <- pay; bad$date[1] <- as.Date('2022-03-02'); stopifnot(inherits(try(triangle(claims,bad,est),silent=TRUE),'try-error'))
bad <- pay; bad$amount[1] <- 301; stopifnot(!all(triangle(claims,bad,est)==target))
price <- function(ultimate,exposure,trend,expense,margin) { stopifnot(exposure>0, 1-(expense+margin)>1e-12); ultimate/exposure*(1+trend)/(1-expense-margin) }
stopifnot(isTRUE(all.equal(price(600000,1000,.05,.25,.05),900)), inherits(try(price(600000,0,.05,.25,.05),silent=TRUE),'try-error'), inherits(try(price(600000,1000,.05,.7,.3),silent=TRUE),'try-error'), inherits(try(price(600000,1000,.05,.8,.3),silent=TRUE),'try-error'), inherits(try(price(600000,1000,.05,.7,.3-5e-13),silent=TRUE),'try-error'))
cat('R triangles and mutation/date checks passed; price 900; zero denominators rejected\n')
