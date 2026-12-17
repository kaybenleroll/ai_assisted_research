"""Illustrate the stated three-point occurrence layer, in £000."""
from pathlib import Path
import os
import matplotlib.pyplot as plt

losses = [100, 200, 300]
recovery = [0, 100, 150]
fig, ax = plt.subplots(figsize=(7, 3.8))
x = [0, 1, 2]
ax.bar([i - .18 for i in x], losses, width=.36, label='Gross event loss')
ax.bar([i + .18 for i in x], recovery, width=.36, label='Layer recovery', hatch='//')
ax.set(xticks=x, xticklabels=['£100k', '£200k', '£300k'], ylabel='£000 per event',
       xlabel='Stipulated event severity (equally likely)', title='Gross loss and occurrence-layer recovery')
ax.legend()
fig.tight_layout()
fig.savefig(Path(os.environ.get('EXAMPLE_OUT', Path(__file__).parent)) / 'layer_pricing.png', dpi=160)
