# Run from the primer directory. An optional argument sets the output PNG.
library(ggplot2)
library(dplyr)
library(tidyr)

# Source the complete reader example, including its independent tests.
case <- new.env()
invisible(capture.output(source("examples/care_states.R", local = case)))
occupancy <- case$results |> select(scenario, year, care)

# Reconcile each annual value to the probability of every path in care
# on that date. Keep paths with later recovery, re-entry or death.
path_check <- case$paths |>
  pivot_longer(year1:year3, names_to = "year", names_prefix = "year",
               names_transform = list(year = as.integer), values_to = "state") |>
  filter(state == "care") |>
  summarise(check = sum(probability), .by = c(scenario, year))
verified <- inner_join(occupancy, path_check, by = c("scenario", "year"),
                       relationship = "one-to-one", unmatched = "error")
stopifnot(nrow(verified) == 6, all(abs(verified$care - verified$check) < 1e-12))

# The chart and the accessible table both use the original entrants.
percent <- function(x) paste0(sub("\\.?0+$", "", sprintf("%.3f", 100 * x)), "%")
accessible <- occupancy |>
  pivot_wider(names_from = scenario, values_from = care) |>
  arrange(year) |>
  transmute(year, original = percent(base), slower = percent(lower_recovery),
            percentage_points = round(100 * (lower_recovery - base), 2))
print(as.data.frame(accessible), row.names = FALSE)

# Label each bar with its scenario and percentage. A common zero-based
# scale lets readers compare years in a monochrome printout.
plot_data <- occupancy |>
  mutate(
    assessment = paste("Year", year),
    assumption = factor(scenario, levels = c("lower_recovery", "base"),
                        labels = c("Slower recovery", "Base")),
    label = percent(care)
  )
ink <- "#172D40"
chart <- ggplot(plot_data, aes(x = care, y = assumption)) +
  geom_col(aes(fill = scenario), width = 0.66) +
  geom_label(aes(label = label), hjust = -0.03, size = 5, colour = ink,
             fontface = "bold", fill = "white", linewidth = 0,
             label.padding = grid::unit(2, "pt")) +
  facet_grid(rows = vars(assessment)) +
  scale_fill_manual(values = c(base = "#253F60", lower_recovery = "#166976"),
                    guide = "none") +
  scale_x_continuous(
    limits = c(0, 0.235), breaks = (0:4) * 0.05, labels = percent,
    expand = expansion(mult = 0)
  ) +
  labs(
    title = "How does slower recovery change the share in care?",
    subtitle = "The model lowers the annual chance of recovery from 20% to 10%.",
    x = "Share of original entrants qualifying for care at year end",
    y = NULL
  ) +
  theme_minimal(base_size = 15) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(face = "bold", size = 18, colour = ink),
    plot.subtitle = element_text(size = 13, colour = ink, margin = margin(b = 12)),
    strip.text.y = element_text(angle = 0, face = "bold", colour = ink),
    axis.title.x = element_text(size = 14, colour = ink, margin = margin(t = 8)),
    axis.text = element_text(size = 13, colour = ink),
    axis.text.y = element_text(margin = margin(r = 8)),
    panel.grid.major.y = element_blank(),
    panel.grid.major.x = element_line(colour = "#C6D0D6"),
    panel.grid.minor = element_blank(),
    panel.spacing.y = grid::unit(10, "pt"),
    plot.margin = margin(12, 12, 10, 12)
  )

args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "figures/care_occupancy.png"
ggsave(path, chart, width = 9, height = 5.2, units = "in", dpi = 180, bg = "white")
