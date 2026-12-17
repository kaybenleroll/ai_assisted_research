"""Show two distinct dependence illustrations; no calibration is implied."""
from pathlib import Path
import os
from math import sqrt
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
axes[0].bar(['Correlation 0.25', 'Correlation 1'], [sqrt(16600), 160],
            color=['#295d8a', '#8d4e20'], hatch=['', '//'])
axes[0].set(title='Aggregate standard deviation', ylabel='£000')
axes[1].bar(['Independent', 'Same event'], [1, 10],
            color=['#295d8a', '#8d4e20'], hatch=['', '//'])
axes[1].set(title='Probability both events occur', ylabel='Percent')
fig.tight_layout()
fig.savefig(Path(os.environ.get('EXAMPLE_OUT', Path(__file__).parent)) / 'dependence.png', dpi=160)
