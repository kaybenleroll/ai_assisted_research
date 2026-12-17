"""Draw the synthetic normalized limited-loss curve."""
import os
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

losses = np.array([100.0, 200.0, 300.0])
limits = np.linspace(0, 300, 301)
curve = np.minimum(losses[:, None], limits).mean(axis=0) / losses.mean()
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(limits, curve)
ax.scatter([100, 250], [0.5, 11 / 12], color='darkred', zorder=3)
ax.set(xlabel='Loss limit (£000)', ylabel='Normalized limited expected loss',
       title='Synthetic discrete-severity limited-loss curve', ylim=(0, 1.05))
ax.grid(alpha=0.25)
fig.tight_layout()
out = Path(os.environ.get('EXAMPLE_OUT', Path(__file__).parent))
fig.savefig(out / 'practical_curve.png', dpi=150)
