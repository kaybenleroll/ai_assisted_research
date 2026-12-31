"""Plot the synthetic disability cohort used in the standalone example."""

import contextlib
import io
import runpy
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Reuse the example's calculated tables and checks, without changing its inputs.
with contextlib.redirect_stdout(io.StringIO()):
    case = runpy.run_path("examples/income_duration.py")

base = case["base"]
slow = case["slow"]
assert base.end.tolist() == [80, 60, 50, 40, 20]
assert slow.end.tolist() == [80, 60, 52, 44, 28]

fig, ax = plt.subplots(figsize=(9, 4.8), layout="constrained")
ax.plot(base.month, base.end, marker="o", linewidth=2.5, label="Base recovery")
ax.plot(slow.month, slow.end, marker="s", linestyle="--", linewidth=2.5, label="Slower recovery")
ax.axvspan(2.5, 5.25, color="#f0f3f5", zorder=0)
ax.text(3.75, 88, "Payment months", ha="center", fontsize=11)
ax.set(title="How does recovery affect the number still disabled?",
       xlabel="Month end after onset", ylabel="People still disabled, out of 100 onsets")
ax.set_xticks(range(1, 6))
ax.set_ylim(0, 100)
ax.grid(axis="y", color="#d3dce2")
ax.legend(frameon=False, loc="lower left")
path = sys.argv[1] if len(sys.argv) > 1 else "figures/income_duration.png"
fig.savefig(path, dpi=180, facecolor="white")
