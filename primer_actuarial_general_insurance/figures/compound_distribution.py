"""Plot the stated compound Poisson example, using a negligible finite truncation."""
from math import exp, factorial
from pathlib import Path
import os
import matplotlib.pyplot as plt

# Poisson thinning: £100 and £300 claims each occur with mean one.
probabilities = []
for units in range(25):
    # For displayed loss k, only j = 0,...,floor(k/3) £300 claims are possible.
    probability = sum(
        exp(-2) / (factorial(units - 3 * large_count) * factorial(large_count))
        for large_count in range(units // 3 + 1)
    )
    probabilities.append(probability)

fig, ax = plt.subplots(figsize=(8, 3.8))
ax.bar([100 * k for k in range(len(probabilities))], probabilities, width=70, color='#245b8a')
ax.axvline(400, color='#a12b26', linestyle='--', label='Mean £400')
ax.set(xlabel='Annual aggregate loss (£)', ylabel='Probability',
       title='Compound annual loss under the stipulated model')
ax.legend()
fig.tight_layout()
fig.savefig(Path(os.environ.get('EXAMPLE_OUT', Path(__file__).parent)) / 'compound_poisson.png', dpi=160)
