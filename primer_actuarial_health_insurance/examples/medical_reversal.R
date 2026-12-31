# sync:begin medical-reversal
library(dplyr)
library(tibble)

# One visit, separate from the claims ledger. The original payment and
# its replacement are cash outflows. The reversal cancels the first outflow.
transactions <- tribble(
  ~id,  ~service, ~posted,      ~kind,      ~linked_to, ~cents,
  "T1", "V1",     "2024-01-31", "transfer", NA,          5120,
  "T2", "V1",     "2024-02-01", "reversal", "T1",       -5120,
  "T3", "V1",     "2024-02-02", "reissue",  "T2",        5120
) |>
  mutate(posted = as.Date(posted))

net_cash <- function(records, cutoff) {
  # The cut-off includes the entire posting day. Intraday times would
  # require a separate rule for the order of postings on the same day.
  date_only <- function(x) {
    inherits(x, "Date") && all(is.finite(x)) && all(as.numeric(x) %% 1 == 0)
  }

  if (length(cutoff) != 1 || !date_only(cutoff)) stop("Expected a date-only cut-off")
  if (!date_only(records$posted)) stop("Missing or invalid posting date")

  # A later correction cannot change an earlier snapshot.
  visible <- records |> filter(posted <= cutoff)

  if (anyNA(visible$id) || anyDuplicated(visible$id)) {
    stop("Missing or duplicate transaction ID")
  }
  kinds <- c("transfer", "reversal", "reissue")
  if (anyNA(visible$service) || !all(visible$kind %in% kinds)) {
    stop("Missing service or invalid transaction type")
  }
  if (!all(is.na(visible$linked_to) == (visible$kind == "transfer"))) {
    stop("Only transfers may omit a link")
  }

  # Positive cents are paid out. Whole cents allow exact cancellation.
  cents <- visible$cents
  if (!is.numeric(cents) || !all(is.finite(cents))) stop("Expected finite amounts")
  if (!all(cents == floor(cents))) stop("Expected whole cents")
  if (!all(if_else(visible$kind == "reversal", cents < 0, cents > 0))) {
    stop("Incorrect transaction sign")
  }

  # Match each correction to exactly one earlier posting for this service.
  # A second correction against the same posting would count it twice.
  corrections <- visible |> filter(kind != "transfer")
  if (anyDuplicated(corrections$linked_to)) stop("Repeated correction link")
  links <- corrections |>
    left_join(
      visible, by = c("linked_to" = "id"), keep = TRUE,
      suffix = c("", "_prior"), relationship = "one-to-one"
    )
  if (anyNA(links$id_prior)) stop("Orphan correction")

  # Only full corrections are allowed here. A reversal cancels a transfer
  # and a reissue cancels that reversal, each for the opposite signed amount.
  expected <- recode(links$kind, reversal = "transfer", reissue = "reversal")
  valid <- links$kind_prior == expected &
    links$service == links$service_prior &
    links$posted > links$posted_prior &
    links$cents == -links$cents_prior
  if (!all(valid)) stop("Inconsistent correction")

  sum(visible$cents)
}

# Take one snapshot per day, starting before the first transfer.
dates <- seq(as.Date("2024-01-30"), as.Date("2024-02-02"), by = "day")
snapshots <- tibble(
  as_of = dates,
  net_cents = vapply(dates, function(date) net_cash(transactions, date), 0)
)
cat("Signed postings in cents\n")
print(transactions)
cat("Cumulative net cash paid in cents at each day end\n")
print(snapshots)
# sync:end medical-reversal

# Deliberate error: count both positive postings but omit the reversal.
posted <- transactions |> filter(posted <= last(dates))
wrong_gross <- sum(posted$cents[posted$cents > 0])
reversal <- posted$cents[posted$kind == "reversal"]
correct_net <- last(snapshots$net_cents)
first_transfer <- snapshots |> filter(as_of == as.Date("2024-01-31")) |> pull(net_cents)
cat(sprintf("Ignoring the reversal: %.2f. Signed net: %.2f\n",
            wrong_gross / 100, correct_net / 100))
stopifnot(length(reversal) == 1, wrong_gross + reversal == correct_net,
          wrong_gross == 2 * first_transfer)

# The reissue leaves one net first instalment. Add the two later instalments.
stopifnot(
  identical(snapshots$net_cents, c(0, 5120, 0, 5120)),
  identical(diff(snapshots$net_cents), c(5120, -5120, 5120)),
  last(snapshots$net_cents) + 960 + 320 == 6400
)

# A missing original or a repeated ID must stop the calculation.
orphan <- transactions |> filter(id != "T1")
duplicate <- bind_rows(transactions, slice(transactions, 1))
expect_invalid <- function(records, message, cutoff = last(dates)) {
  result <- try(net_cash(records, cutoff), silent = TRUE)
  stopifnot(inherits(result, "try-error"), grepl(message, result, fixed = TRUE))
}
expect_invalid(orphan, "Orphan correction")
expect_invalid(duplicate, "duplicate")
for (amount in c(NA_real_, Inf, -Inf, 5120.5, 0)) {
  invalid <- transactions
  invalid$cents[1] <- amount
  expect_invalid(invalid, if (isTRUE(amount == 0)) "sign" else "Expected")
}
expect_invalid(mutate(transactions, cents = -cents), "sign")

for (date in list(as.Date(NA), as.POSIXct("2024-02-02 12:00", tz = "UTC"), "2024-02-02")) {
  expect_invalid(transactions, "cut-off", date)
  expect_invalid(mutate(transactions, posted = date), "posting")
}
expect_invalid(mutate(transactions, kind = NA_character_), "type")
expect_invalid(mutate(transactions, kind = "refund"), "type")
expect_invalid(mutate(transactions, linked_to = c("T2", "T1", "T2")), "link")
expect_invalid(mutate(transactions, linked_to = c(NA, NA, "T2")), "link")
expect_invalid(mutate(transactions, linked_to = c(NA, "T1", "T1")), "Repeated correction link")
expect_invalid(mutate(transactions, linked_to = c(NA, "T1", "T3")), "Inconsistent")
expect_invalid(mutate(transactions, service = c("V1", "V2", "V1")), "Inconsistent")

# A later transfer changes only the snapshots that include its posting date.
future <- transactions |>
  slice(1) |>
  mutate(id = "T4", posted = as.Date("2024-02-29"), cents = 960)
extended <- bind_rows(transactions, future)
earlier <- vapply(dates, function(date) net_cash(extended, date), 0)
stopifnot(identical(earlier, snapshots$net_cents),
          net_cash(extended, as.Date("2024-02-29")) == 6080)
cat("Invalid histories rejected. Later transfer preserved earlier snapshots.\n")
