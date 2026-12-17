"""Plot the synthetic 2024 deductible experience from the policy example."""
import os
from pathlib import Path
import runpy
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
case = runpy.run_path(str(root / "examples" / "policy_records.py"))
experience = case["experience"]
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(experience["deductible"].astype(str), experience["frequency"], color="#31688e")
ax.set_xlabel("Deductible (£)")
ax.set_ylabel("Reported claims per earned policy-year")
ax.set_title("Synthetic 2024 experience by deductible")
fig.tight_layout()
output = Path(os.environ.get("EXAMPLE_OUT", root / "figures"))
fig.savefig(output / "policy_frequency.png", dpi=150)
