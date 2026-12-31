# Run from the primer directory. An optional first argument sets the PNG path.
library(ggplot2)

# The example calculates the March estimates before creating the May holdout.
# Read its saved results, keeping the later observation in its own row.
case <- new.env()
invisible(capture.output(source("examples/medical_runoff.R", local = case)))

estimates <- case$quarter |>
  select(scenario, known_unpaid, unseen, unpaid)

# Use subsequent payments on first-quarter services to reconstruct the amount
# unpaid in March. The amount still unpaid in May is a different quantity.
outcome <- tibble(
  scenario = "closed",
  known_unpaid = sum(case$frozen$known_unpaid),
  unseen = sum(case$closed$benefit) - sum(case$frozen$benefit),
  unpaid = sum(case$paid_later$cash)
)
amounts <- bind_rows(estimates, outcome) |>
  mutate(scenario = factor(scenario, levels = c("closed", "delay", "historical"))) |>
  arrange(desc(scenario))

# Reconcile the plotted amounts against dated transactions and service counts.
# March cash divided by its completion fraction gives the March ultimate.
march_cash <- 11 * 68 + 1684 + 1284
reported <- 11 * 68 + 2 * 1684
known <- (32 * 68 + 2 * 1684) * 0.05 + (1684 - 1284)
unseen <- c(march_cash / 0.80 - reported, march_cash / 0.55 - reported,
            24 * 68 + 1684)
stopifnot(
  identical(as.character(amounts$scenario), c("historical", "delay", "closed")),
  all(abs(amounts$known_unpaid - known) < 1e-8),
  all(abs(amounts$unseen - unseen) < 1e-8),
  all(abs(amounts$unpaid - (known + unseen)) < 1e-8),
  all(case$closed$known_unpaid == 0)
)
print(as.data.frame(amounts), row.names = FALSE, digits = 9)

# Keep the known amount on the left in each row. Direct labels survive
# monochrome printing, and the divider separates estimates from hindsight.
parts <- amounts |>
  mutate(known_unpaid_offset = known_unpaid) |>
  pivot_longer(c(known_unpaid, unseen), names_to = "type", values_to = "cost") |>
  mutate(
    type = factor(type, levels = c("known_unpaid", "unseen")),
    centre = if_else(type == "known_unpaid", 0, known_unpaid_offset) + cost / 2
  )
money <- scales::label_number(accuracy = 0.01, big.mark = ",")
ink <- "#172D40"
rows <- c(
  historical = "31 March estimate\n80% assumed paid",
  delay = "31 March estimate\n55% assumed paid",
  closed = "31 May review\nObserved outcome"
)

chart <- ggplot(parts, aes(y = scenario)) +
  geom_hline(yintercept = 1.5, colour = "#8799A3", linewidth = 0.45) +
  geom_col(aes(x = cost, fill = type), position = position_stack(reverse = TRUE),
           width = 0.61, orientation = "y") +
  geom_text(aes(x = centre, label = money(cost), colour = type),
            size = 4.65, fontface = "bold") +
  geom_label(data = amounts, aes(x = unpaid, label = money(unpaid)),
             hjust = -0.07, size = 5, fontface = "bold", colour = ink,
             linewidth = 0, fill = "white", label.padding = grid::unit(2, "pt")) +
  scale_fill_manual(
    values = c(known_unpaid = "#BADFE2", unseen = "#253F60"),
    labels = c("Reported but unpaid", "Unreported at 31 March")
  ) +
  scale_colour_manual(values = c(known_unpaid = ink, unseen = "white"),
                      guide = "none") +
  scale_y_discrete(labels = rows, expand = expansion(add = 0.51)) +
  scale_x_continuous(
    limits = c(0, 4850), breaks = seq(0, 4000, 1000),
    labels = scales::label_comma(), expand = expansion(mult = 0)
  ) +
  labs(
    title = "How much was still unpaid on 31 March?",
    subtitle = "Insurer benefits for care in January–March 2026, in currency units",
    x = NULL, y = NULL, fill = NULL
  ) +
  theme_minimal(base_size = 15) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(face = "bold", size = 19, colour = ink),
    plot.subtitle = element_text(size = 14, colour = ink, margin = margin(t = 3)),
    legend.position = "top",
    legend.justification = "left",
    legend.margin = margin(6, 0, 1, 0),
    legend.text = element_text(size = 14, colour = ink),
    axis.text = element_text(size = 13, colour = ink),
    axis.text.y = element_text(margin = margin(r = 9), lineheight = 1.1),
    panel.grid.major.y = element_blank(),
    panel.grid.major.x = element_line(colour = "#CFDADD"),
    panel.grid.minor = element_blank(),
    plot.margin = margin(12, 12, 10, 12)
  )

args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "figures/medical_claims_development.png"
ggsave(path, chart, width = 9, height = 4.8, units = "in", dpi = 180, bg = "white")
