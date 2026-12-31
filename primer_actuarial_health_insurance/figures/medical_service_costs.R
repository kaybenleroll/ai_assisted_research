# Run from the primer directory. The optional argument overrides the PNG path.
library(ggplot2)

# Use the same enrolments and closed service lines as the reader's example.
# Source it in its own environment so figure variables cannot alter the case.
case <- new.env()
invisible(capture.output(source("examples/medical_records.R", local = case)))

costs <- case$claims |>
  summarise(benefit = sum(insurer), .by = c(group, service)) |>
  left_join(select(case$annual, group, months), by = "group",
            relationship = "many-to-one") |>
  mutate(cost = benefit / months)

# Check the graph in a second way, from annual counts and benefits per service.
expected <- tribble(
  ~group, ~service,     ~benchmark,
  "A",    "visit",       180 * 64 / 900,
  "A",    "admission",   9 * 1600 / 900,
  "B",    "visit",       120 * 64 / 300,
  "B",    "admission",   12 * 1600 / 300
)
checked <- inner_join(costs, expected, by = c("group", "service"),
                      relationship = "one-to-one", unmatched = "error")
stopifnot(all(checked$cost == checked$benchmark))

accessible_table <- costs |>
  select(group, service, cost) |>
  pivot_wider(names_from = service, values_from = cost) |>
  mutate(total = visit + admission) |>
  arrange(group)
totals <- inner_join(accessible_table, case$annual, by = "group",
                     relationship = "one-to-one", unmatched = "error")
stopifnot(all(totals$total == totals$per_member_month))
print(accessible_table)

# Keep both panels on the same zero-based scale. Labels identify each group
# and amount even when the colour information is lost.
plot_data <- costs |>
  mutate(
    service = factor(service, c("visit", "admission"),
                     c("Clinic visits", "Hospital admissions")),
    label = factor(paste("Group", group), c("Group B", "Group A"))
  )
chart <- ggplot(plot_data, aes(cost, label)) +
  geom_col(aes(fill = group), width = 0.63) +
  geom_label(aes(label = sprintf("%.2f", cost)), hjust = -0.07,
            fill = "white", linewidth = 0, label.padding = grid::unit(2, "pt"),
            size = 5, fontface = "bold", colour = "#172D40") +
  facet_grid(rows = vars(service)) +
  scale_fill_manual(values = c(A = "#166976", B = "#253F60"), guide = "none") +
  scale_x_continuous(limits = c(0, 75), breaks = seq(0, 70, 10),
                     expand = expansion(mult = 0)) +
  labs(
    title = "Which service accounts for more of the cost gap?",
    subtitle = "Insurer benefit per member-month in 2024 (currency units)",
    x = NULL, y = NULL
  ) +
  theme_minimal(base_size = 15) +
  theme(
    plot.title.position = "plot",
    plot.title = element_text(face = "bold", size = 18, colour = "#172D40"),
    plot.subtitle = element_text(size = 14, margin = margin(b = 12)),
    strip.text.y = element_text(angle = 0, face = "bold", colour = "#172D40"),
    axis.text = element_text(size = 13, colour = "#172D40"),
    axis.text.y = element_text(margin = margin(r = 8)),
    panel.grid.major.y = element_blank(),
    panel.grid.major.x = element_line(colour = "#C6D0D6"),
    panel.grid.minor = element_blank(),
    panel.spacing.y = grid::unit(12, "pt"),
    plot.margin = margin(12, 12, 10, 12)
  )

args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "figures/medical_service_costs.png"
ggsave(path, chart, width = 9, height = 4.65, units = "in", dpi = 180, bg = "white")
