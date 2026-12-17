"""Generate synthetic illustrations from the primer's stated teaching case."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.size': 11, 'savefig.dpi': 160})

# Strict exceedance, evaluated directly from the five equally weighted years.
maximum = [0, 100, 300, 200, 250]
aggregate = [0, 100, 300, 400, 250]
thresholds = sorted(set(maximum + aggregate))
fig, ax = plt.subplots(figsize=(7, 4))
for values, label, colour, style in [(maximum, 'Occurrence: annual maximum', '#135b96', '-'),
                                      (aggregate, 'Aggregate: annual sum', '#a84318', '--')]:
    probabilities = [sum(x > t for x in values) / len(values) for t in thresholds]
    ax.step(thresholds, probabilities, where='post', label=label, color=colour, linestyle=style, linewidth=2)
    ax.plot(thresholds, probabilities, 'o', color=colour, markersize=4)
ax.set(xlabel='Threshold (£000)', ylabel='Proportion of years above threshold', ylim=(-.03, 1.03), xlim=(0, 420))
ax.set_yticks([0, .2, .4, .6, .8, 1]); ax.grid(alpha=.25); ax.legend(loc='upper right')
fig.tight_layout(); fig.savefig(out/'exceedance.png'); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 2.8))
ax.add_patch(Rectangle((0, 0), 100, 1, color='#8eb0cf', label='Retained below attachment'))
ax.add_patch(Rectangle((100, 0), 150, 1, color='#e5b35b', label='Treaty layer (up to 150)'))
ax.add_patch(Rectangle((250, 0), 100, 1, facecolor='#8eb0cf', edgecolor='#173d5c', hatch='///', linewidth=1, label='Retained above exhaustion'))
for x, label in [(100, '100 attachment'), (250, '250 exhaustion')]:
    ax.axvline(x, color='black', linewidth=1); ax.text(x, 1.1, label, ha='center', fontsize=10)
ax.set(xlim=(0, 350), ylim=(0, 1.65), xlabel='Covered loss per occurrence (£000)', yticks=[])
ax.legend(loc='upper center', bbox_to_anchor=(.5, -.4), ncol=1, frameon=False, fontsize=9)
fig.subplots_adjust(bottom=.42, top=.88); fig.savefig(out/'treaty_layer.png'); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 3.2)); ax.set_xlim(0, 10); ax.set_ylim(0, 3.3); ax.axis('off')
boxes = [(0.1, 'Monitor\nnew report'), (2.1, 'Diagnose\nreporting lag'), (4.1, 'Re-select\nassumptions'), (6.1, 'Recalculate\nreserve and price'), (8.1, 'Decide\nand monitor')]
for x, label in boxes:
    ax.add_patch(Rectangle((x, 1.35), 1.7, 1.1, facecolor='#edf4fa', edgecolor='#184e77', linewidth=1.5))
    ax.text(x+.85, 1.9, label, ha='center', va='center', fontsize=10)
for i in range(len(boxes)-1):
    ax.add_patch(FancyArrowPatch((boxes[i][0]+1.7, 1.9), (boxes[i+1][0], 1.9), arrowstyle='->', mutation_scale=14))
ax.annotate('', xy=(.95, 1.3), xytext=(8.95, 1.3), arrowprops={'arrowstyle':'->', 'connectionstyle':'arc3,rad=-.22'})
ax.text(5, .15, 'New evidence starts another review', ha='center', fontsize=10)
fig.tight_layout(); fig.savefig(out/'control_cycle.png'); plt.close(fig)

# Dates of C2, including the as-of boundary that excludes its later report.
fig, ax = plt.subplots(figsize=(9, 2.8)); ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis('off')
ax.annotate('', xy=(9.5, 1.4), xytext=(.4, 1.4), arrowprops={'arrowstyle':'->', 'linewidth':1.5})
for x, date, detail, above in [(1, '20 Dec 2024', 'C2 occurs', True), (3.4, '31 Dec 2024', 'valuation: C2 not yet known', False), (6.2, '10 Jan 2025', 'C2 reported', True), (8.5, '1 Feb 2025', 'payment and updated snapshot', False)]:
    ax.plot(x, 1.4, 'o', color='#135b96')
    y = 2 if above else .55
    ax.text(x, y, date + '\n' + detail, ha='center', va='center', fontsize=9)
    ax.plot([x,x], [1.4, 1.75 if above else .85], color='#135b96')
fig.tight_layout(); fig.savefig(out/'claim_timeline.png'); plt.close(fig)

# The finite count/severity model, probabilities in sixteenths.
fig, ax = plt.subplots(figsize=(7, 3.8))
loss = [0, 100, 200, 300, 400, 600]
prob = [8/16, 2/16, 1/16, 2/16, 2/16, 1/16]
ax.bar([str(x) for x in loss], prob, color=["#3676a3"] * 4 + ["#a84318"] * 2)
ax.set(xlabel="Annual aggregate loss (£)", ylabel="Probability", ylim=(0, .56))
ax.axvline(3.5, color="black", linestyle="--", linewidth=1)
ax.text(4.05, .29, "Above £300: 3/16", fontsize=10)
fig.tight_layout(); fig.savefig(out/'aggregate_distribution.png'); plt.close(fig)

# Conditional unpaid claim estimates from the paid/incurred diagnostic.
fig, ax = plt.subplots(figsize=(7, 3.8))
labels = ["No tail", "Tail 1.10", "Tail 1.20", "Tail 1.10 +\n5% unpaid inflation"]
values = [82.5, 93.75, 105, 98.4375]
ax.barh(labels, values, color=["#6e94b1", "#3476a5", "#174a70", "#a84318"])
for i, v in enumerate(values): ax.text(v + 1, i, f"{v:g}", va="center")
ax.set(xlabel="Conditional unpaid estimate (£000)", xlim=(0, 125))
fig.tight_layout(); fig.savefig(out/'reserve_sensitivity.png'); plt.close(fig)

# Derive annual values from the same five event sets used by the case example.
event_years = [[], [100], [300], [200, 200], [250]]
gross_years = [sum(year) for year in event_years]
net_years = [sum(loss - min(max(loss - 100, 0), 150) for loss in year)
             for year in event_years]
assert gross_years == [0, 100, 300, 400, 250]
assert net_years == [0, 100, 150, 200, 100]
assert sum(gross_years) / 5 == 210 and sum(net_years) / 5 == 110
# Five equally weighted catalogue years, independently sorted.
fig, ax = plt.subplots(figsize=(7, 3.8))
x = range(1, 6)
ax.plot(x, sorted(gross_years), "o-", label="Gross")
ax.plot(x, sorted(net_years), "s--", label="Retained")
ax.axvline(4, color="black", linestyle=":", linewidth=1)
ax.set(xlabel="Rank among five equally weighted years (sorted separately)", ylabel="Annual catastrophe loss (£000)", xticks=list(x))
ax.legend(); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(out/'gross_retained_rank.png'); plt.close(fig)

# Future pricing cost basis: all amounts are £000 for 1,000 policy-years.
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.bar(['Gross', 'Net'], [315, 315], label='Trended ordinary', color='#3676a3')
ax.bar(['Gross', 'Net'], [210, 110], bottom=[315, 315], label='Catastrophe loss on each basis', color='#e5b35b')
ax.bar(['Net'], [110], bottom=[425], label='Treaty cost', color='#a84318')
ax.set(ylabel='Expected cost basis (£000)', ylim=(0, 620))
ax.text(0, 535, '525', ha='center'); ax.text(1, 545, '535', ha='center')
ax.legend(loc='upper center', bbox_to_anchor=(.5, -.18), ncol=2, fontsize=9); fig.tight_layout()
fig.savefig(out/'pricing_basis.png'); plt.close(fig)

# Observed incurred development, not projected points or zero-filled cells.
incurred_development = {2022: [500, 550, 600], 2023: [400, 440], 2024: [500]}
fig, ax = plt.subplots(figsize=(7, 3.8))
for (year, observed), marker, style in zip(incurred_development.items(), ['o', 's', 'x'], ['-', '--', ':']):
    ax.plot([12, 24, 36][:len(observed)], observed, marker=marker, linestyle=style, markersize=8, label=str(year))
ax.annotate('2022 and 2024 both 500 at age 12', xy=(12, 500), xytext=(15, 565), arrowprops={'arrowstyle': '->'}, fontsize=9)
ax.set(xlabel='Grouped development age (months)', ylabel='Cumulative incurred (£000)', xticks=[12, 24, 36])
ax.legend(title='Accident year'); ax.grid(alpha=.25); fig.tight_layout()
fig.savefig(out/'incurred_development.png'); plt.close(fig)
