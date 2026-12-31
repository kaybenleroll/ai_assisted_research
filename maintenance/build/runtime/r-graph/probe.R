.libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
stopifnot(getRversion() == "4.5.3")

library(igraph)
library(tidygraph)
library(ggraph)
library(dplyr)
library(ggplot2)
library(tidyr)

stopifnot(packageVersion("igraph") == "2.3.0")
stopifnot(packageVersion("tidygraph") == "1.3.1")
stopifnot(packageVersion("ggraph") == "2.2.2")
stopifnot(packageVersion("dplyr") == "1.2.1")
stopifnot(packageVersion("lubridate") == "1.9.5")
tabular <- tibble::tibble(group = c("a", "a", "b"), amount = c(1, 2, 4)) |>
  group_by(group) |> summarise(amount = sum(amount), .groups = "drop")
stopifnot(identical(tabular$amount, c(3, 4)))
stopifnot(nrow(tidyr::pivot_longer(tabular, cols = amount)) == 2)

transactions <- tibble::tibble(
  txn_date = as.Date(c("2025-02-01", "2025-02-28", "2025-03-01")),
  amount = c(10, 20, 40)
)
monthly <- transactions |>
  mutate(month = lubridate::floor_date(txn_date, "month")) |>
  group_by(month) |>
  summarise(orders = n(), revenue = sum(amount), .groups = "drop")
stopifnot(identical(monthly$month, as.Date(c("2025-02-01", "2025-03-01"))))
stopifnot(identical(monthly$orders, c(2L, 1L)))
stopifnot(identical(monthly$revenue, c(30, 40)))

g <- make_graph(c(1, 2, 2, 3, 4, 5), directed = FALSE, n = 5)
L <- as.matrix(laplacian_matrix(g, normalization = "unnormalized", sparse = FALSE))
stopifnot(max(abs(L - t(L))) < 1e-12)
stopifnot(max(abs(L %*% rep(1, vcount(g)))) < 1e-12)

tg <- as_tbl_graph(g) |>
  activate(nodes) |>
  mutate(component = group_components())
stopifnot(nrow(as.data.frame(tg, active = "nodes")) == 5)

message(sprintf(
  "primer-r-graph-probe: R=%s igraph=%s tidygraph=%s ggraph=%s dplyr=%s lubridate=%s",
  getRversion(), packageVersion("igraph"), packageVersion("tidygraph"),
  packageVersion("ggraph"), packageVersion("dplyr"), packageVersion("lubridate")
))
