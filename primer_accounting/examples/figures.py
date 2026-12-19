"""Generate decision-relevant SVGs from the verified case tables.

Run from the primer directory with examples/figures.py <output-directory>.
The example runner supplies EXAMPLE_OUT for its disposable render check.
"""

import os
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import pandas as pd

from bridge import check_controls, statements
from contracts import claims_schedule, service_schedule
from decision import budget_comparison, order_scenarios
from ledger import close_case, inputs, read

plt.rcParams.update({
    "font.size": 11,
    "svg.fonttype": "none",
    "svg.hashsalt": "accounting-2026",
    "axes.spines.top": False,
    "axes.spines.right": False,
})
TEAL = "#187675"
ORANGE = "#B75921"
BLUE = "#254E75"


def save(fig, destination, name, metadata=None):
    path = destination / f"{name}.svg"
    fig.savefig(path, bbox_inches="tight", metadata={"Date": None, **(metadata or {})})
    plt.close(fig)

    # Matplotlib leaves redundant spaces at the ends of SVG path-data lines.
    # Retain all line breaks (including the final newline) and text inside
    # elements. The newline remains an SVG path command separator.
    lines = path.read_text(encoding="utf-8").split("\n")
    path.write_text("\n".join(line.rstrip(" \t") for line in lines), encoding="utf-8")


def document_trace(events, warehouse, journal, destination):
    # The journal has already been generated and reconciled by close_case().
    # Retrieve the two postings by their original source ID, not row position.
    invoice = events.set_index("source_id").loc["J17"]
    dispatch = warehouse.set_index("source_id").loc["J17"]
    postings = journal.loc[journal["source_id"] == "J17"].set_index(["posting", "account"])
    debt = postings.loc[("invoice", "Gross receivables"), "signed"]
    revenue = -postings.loc[("invoice", "Revenue"), "signed"]
    cost = postings.loc[("dispatch", "Cost of sales"), "signed"]
    inventory = -postings.loc[("dispatch", "Inventory"), "signed"]
    assert debt == revenue == invoice["amount"]
    assert cost == inventory == -dispatch["units"] * dispatch["unit_cost"]
    profit = revenue - cost

    def money(amount):
        return f"£{amount:,.0f}"

    figure, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.8)
    ax.axis("off")
    ax.text(0.25, 10.55, f"One Harbour delivery on {invoice['event_date']:%d %B %Y}",
            fontsize=14, fontweight="bold", va="top")

    # Read each stage from top to bottom. At the ledger stage, regroup
    # entries by statement account while retaining their posting references.
    stages = [
        (
            8.40, 1.7, "Source documents",
            f"Invoice {invoice.name} · {invoice['party']}\n"
            f"{invoice['units']:g} pumps × {money(invoice['unit_price'])} = {money(revenue)}",
            f"Signed dispatch {dispatch['warehouse_id']}\n"
            f"{-dispatch['units']:g} pumps × {money(dispatch['unit_cost'])} = {money(cost)} cost",
        ),
        (
            6.20, 1.85, "Journal — two balanced pairs",
            f"J17 / invoice\nDR Gross receivables {money(debt)}\nCR Revenue {money(revenue)}",
            f"J17 / dispatch\nDR Cost of sales {money(cost)}\nCR Inventory {money(inventory)}",
        ),
        (
            3.85, 2.0, "General ledger — movements in four accounts",
            f"Gross receivables  DR {money(debt)}\nRef J17 / invoice\n"
            f"Inventory  CR {money(inventory)} · J17 / dispatch",
            f"Revenue  CR {money(revenue)}\nRef J17 / invoice\n"
            f"Cost of sales  DR {money(cost)} · J17 / dispatch",
        ),
        (
            1.00, 2.45, "Statement effects — amounts attributable to J17 only",
            f"Financial position\nReceivables +{money(debt)}\n"
            f"Inventory −{money(inventory)}\nNet assets +{money(profit)}",
            f"Profit or loss\nRevenue +{money(revenue)}\n"
            f"Cost of sales +{money(cost)}\nGross profit +{money(profit)}",
        ),
    ]

    for bottom, height, heading, left, right in stages:
        top = bottom + height
        ax.add_patch(FancyBboxPatch(
            (0.25, bottom), 9.5, height, boxstyle="round,pad=0.04,rounding_size=0.09",
            facecolor="#F3F6F8", edgecolor=BLUE, linewidth=1.1,
        ))
        ax.text(0.48, top - 0.15, heading, fontsize=11.5, fontweight="bold", va="top")
        ax.plot([5.0, 5.0], [bottom + 0.12, top - 0.57], color="#AAB5C0", linewidth=0.8)
        ax.text(0.48, top - 0.68, left, fontsize=10.6, va="top", linespacing=1.24)
        ax.text(5.23, top - 0.68, right, fontsize=10.6, va="top", linespacing=1.24)

    for above, below in zip(stages, stages[1:]):
        ax.annotate("", xy=(5, below[0] + below[1] + 0.04),
                    xytext=(5, above[0] - 0.04),
                    arrowprops={"arrowstyle": "-|>", "color": BLUE, "linewidth": 1.3})
    ax.text(0.25, 0.45, "Cash unchanged at delivery. Later receipts and other transactions are separate.",
            fontsize=10, va="center")
    save(
        figure, destination, "harbour-j17-trace",
        metadata={
            "Title": "Harbour J17 from source evidence to statement effects",
            "Description": (
                f"Invoice J17 and signed dispatch {dispatch['warehouse_id']} support two balanced journal "
                f"pairs: debit gross receivables and credit revenue {money(revenue)}; debit "
                f"cost of sales and credit inventory {money(cost)}. These postings move four "
                f"ledger accounts and increase net assets and gross profit by {money(profit)}. "
                "The diagram shows only the individual delivery; cash is unchanged."
            ),
        },
    )


def waterfall(rows, title, destination, name):
    # Subtotals sit on zero. Signed movements join the preceding total
    # to the next level. Labels distinguish gains and losses without colour.
    fig, ax = plt.subplots(figsize=(8, 4.4), layout="constrained")
    running = 0
    for position, row in enumerate(rows):
        label, amount, subtotal = row
        amount /= 1000
        if subtotal:
            base = 0
            running = amount
            colour, hatch = BLUE, ""
        else:
            base = running
            running += amount
            colour, hatch = (TEAL, "") if amount >= 0 else (ORANGE, "//")
        ax.bar(position, abs(amount), bottom=min(base, base + amount),
               color=colour, hatch=hatch, edgecolor="#333333", width=0.73)
        text = f"{amount:.1f}" if subtotal else f"{amount:+.1f}"
        label_at = min(base, base + amount) if subtotal and amount < 0 else max(base, base + amount)
        label_offset = -14 if subtotal and amount < 0 else 4
        ax.annotate(text, (position, label_at),
                    xytext=(0, label_offset), textcoords="offset points", ha="center",
                    fontsize=10)
    ax.axhline(0, color="#333333", linewidth=1)
    ax.set_xticks(range(len(rows)), [row[0] for row in rows], fontsize=9)
    ax.set_ylabel("£000")
    ax.set_title(title, loc="left")
    ax.use_sticky_edges = False
    ax.margins(y=0.20)
    if all(amount >= 0 for _, amount, subtotal in rows if subtotal):
        ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.17)
    ax.set_axisbelow(True)
    save(fig, destination, name)


def debt_ageing(events, customers, destination):
    fig, ax = plt.subplots(figsize=(8, 3.2), layout="constrained")
    close = pd.Timestamp("2026-02-28")
    for row in customers.itertuples(index=False):
        invoice = events.loc[events["source_id"] == row.invoice]
        delivery = invoice["event_date"].min()
        receipts = events.loc[events["settles"] == row.invoice]
        ax.hlines(row.invoice, delivery, max(close, row.due_date), color=BLUE, linewidth=1.5)
        ax.scatter(delivery, row.invoice, marker="o", s=65, color=BLUE, zorder=3)
        ax.annotate(f"{delivery:%d %b} · £{row.billed / 1000:g}k delivered",
                    (delivery, row.invoice), xytext=(0, 12),
                    textcoords="offset points", ha="left", fontsize=9)
        for receipt in receipts.itertuples(index=False):
            ax.scatter(receipt.event_date, row.invoice, marker="v", color=TEAL, s=90)
            ax.annotate(f"{receipt.event_date:%d %b} · £{receipt.amount / 1000:g}k",
                        (receipt.event_date, row.invoice), xytext=(0, -17),
                        textcoords="offset points", ha="center", fontsize=9)
        ax.scatter(row.due_date, row.invoice, marker="D", s=60, color=ORANGE, zorder=3)
        ax.annotate(f"Due {row.due_date:%d %b}", (row.due_date, row.invoice), xytext=(0, 12),
                    textcoords="offset points", ha="center", fontsize=9)
        ax.annotate(f"£{row.outstanding / 1000:g}k at close",
                    (close, row.invoice), xytext=(6, -17),
                    textcoords="offset points", ha="left", fontsize=9)
    ax.axvline(close, color="#333333", linestyle="--", linewidth=1)
    ax.text(close, 0.97, "28 Feb close", transform=ax.get_xaxis_transform(),
            ha="center", va="top", fontsize=9,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
    ax.set_title("Harbour credit invoices through 28 February 2026", loc="left")
    ax.set_xlabel("Document date (2026)")
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.set_xlim(pd.Timestamp("2026-01-11"), pd.Timestamp("2026-04-04"))
    ax.margins(y=0.65)
    save(fig, destination, "harbour-debt-ageing")


def order_cash(comparison, calendars, destination):
    fig, (contribution, cash) = plt.subplots(
        2, 1, figsize=(8, 6), layout="constrained", height_ratios=(1, 2),
    )
    base = comparison.loc[(comparison["scenario"] == "Unpaid J17") &
                          (comparison["offer"] != "Decline")]
    bars = contribution.barh(base["offer"], base["contribution"] / 1000,
                             height=0.5, color=BLUE)
    contribution.bar_label(bars, fmt="%.1f", padding=4)
    contribution.set_xlabel("Incremental contribution (£000)")
    contribution.set_xlim(0, 5)
    contribution.set_title("Contribution and funding are different constraints", loc="left")

    styles = [
        ("Unpaid J17", "A", ORANGE, "--", "A, J17 unpaid"),
        ("Unpaid J17", "B", TEAL, "-", "B, J17 unpaid"),
        ("J17 collected", "A", BLUE, "-.", "A, J17 pays £10k"),
    ]
    for scenario, offer, colour, linestyle, label in styles:
        series = calendars.loc[(calendars["scenario"] == scenario) &
                               (calendars["offer"] == offer)].sort_values("date")
        cash.step(series["date"], series["cash"] / 1000, where="post",
                  color=colour, linestyle=linestyle, linewidth=2, marker="o",
                  markersize=4, label=label)
    cash.axhline(0, color="#222222", linewidth=1)
    cash.axvline(pd.Timestamp("2026-03-06"), color="#888888", linestyle=":", ymax=0.80)
    cash.annotate("A: −£2.1k\nafter stock purchase", (pd.Timestamp("2026-03-06"), -2.1),
                  xytext=(20, -25), textcoords="offset points", fontsize=9)
    cash.set_ylabel("Cash after event (£000)")
    cash.set_xlabel("March 2026")
    cash.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    cash.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    cash.legend(loc="upper left", fontsize=9, frameon=False, ncol=2)
    cash.margins(y=0.25)
    cash.grid(axis="y", alpha=0.17)
    cash.set_axisbelow(True)
    save(fig, destination, "harbour-order-cash")


def contract_timing(contracts, claims, destination):
    beacon = service_schedule(contracts, "Beacon")
    quay = claims_schedule(contracts, claims)
    end = pd.Timestamp("2026-02-01")
    fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
    for ax, schedule, title in [
        (left, beacon.loc[:end], "Beacon hosted access"),
        (right, quay.loc[:end], "Quay simplified claims"),
    ]:
        dates = schedule.index + pd.offsets.MonthEnd(0)
        ax.plot(dates, schedule["cash"] / 1000, "o-", color=BLUE, label="Cash")
        ax.plot(dates, schedule["remaining_service"] / 1000, "s--",
                color=TEAL, label="Service owed")
        if title.startswith("Quay"):
            ax.plot(dates, schedule["incurred_claims"] / 1000, "D-.",
                    color=ORANGE, label="Claims unpaid")
        ax.set_ylim(bottom=0)
        ax.set_title(title, loc="left", fontsize=11)
        ax.set_ylabel("Closing balance (£000)")
        ax.set_xticks(dates, ["31 Jan 2026", "28 Feb 2026"])
        ax.legend(fontsize=9, frameon=False)
        ax.grid(axis="y", alpha=0.17)
        ax.set_axisbelow(True)
    fig.supxlabel("Independent vertical scales", fontsize=10)
    save(fig, destination, "contracts-timing")


def main():
    destination = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ["EXAMPLE_OUT"])
    data = inputs()
    results = close_case(data)
    summary, bridge = statements(results)
    check_controls(summary)
    document_trace(data["events"], data["warehouse"], results["2026-01"]["period"], destination)
    feb = bridge.loc["2026-02"]
    waterfall([
        ("Operating\nprofit", feb["Operating profit"], True),
        ("Deprec.", feb["Depreciation"], False),
        ("Net\nreceivables", feb["Net receivables"], False),
        ("Inventory", feb["Inventory"], False),
        ("Prepay.", feb["Prepayments"], False),
        ("Trade\npayables", feb["Trade payables"], False),
        ("Utilities\ndue", feb["Utilities due"], False),
        ("Operating\ncash", feb["Operating cash"], True),
        ("Invest.", feb["Investing cash"], False),
        ("Finance", feb["Financing cash"], False),
        ("Bank\nchange", feb["Change in bank"], True),
    ], "February profit to cash", destination, "harbour-cash-bridge")

    budget, variance = budget_comparison(summary, data["events"])
    waterfall([
        ("Original\nbudget", budget.loc["Original", "profit"], True),
        ("Volume", variance.loc["Volume"], False),
        ("Flexible\nbudget", budget.loc["Flexible", "profit"], True),
        ("Price", variance.loc["Price"], False),
        ("Wages", variance.loc["wages"], False),
        ("Credit\nloss", variance.loc["credit_loss"], False),
        ("Shortage", variance.loc["shortage"], False),
        ("Actual", budget.loc["Actual", "profit"], True),
    ], "February profit against budget (£000)", destination, "harbour-budget-bridge")

    customers = results["2026-02"]["customers"]
    debt_ageing(data["events"], customers, destination)
    overdue = customers.query("days_overdue > 0")["outstanding"].sum()
    comparison, calendars, _ = order_scenarios(summary.loc["2026-02", "cash"], overdue)
    order_cash(comparison, calendars, destination)
    contract_timing(read("service_contracts", ["receipt_date", "start_date"]),
                    read("claims", ["record_date"]), destination)


if __name__ == "__main__":
    main()
