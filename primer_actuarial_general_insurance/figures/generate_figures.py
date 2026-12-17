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
