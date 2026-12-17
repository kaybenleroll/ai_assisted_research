"""Check three figures against pinned regeneration and named example inputs.

This checks displayed compound probabilities, layer severities/recoveries, and
both dependence panels. It does not validate the assumptions or other figures.
"""

from contextlib import redirect_stdout
from io import StringIO
from math import exp, factorial, sqrt
import os
from pathlib import Path
import runpy

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

figure_dir = Path(__file__).parent
example_dir = figure_dir.parent / 'examples'
output_dir = Path(os.environ['EXAMPLE_OUT'])

# Scripts are complete examples with printed teaching output and assertions.
# Capture their output here so this check only reports its own results.
with redirect_stdout(StringIO()):
    foundations = runpy.run_path(str(example_dir / 'syllabus_foundations.py'))
    capital = runpy.run_path(str(example_dir / 'capital_liquidity.py'))

for generator, image in [
    ('compound_distribution.py', 'compound_poisson.png'),
    ('layer_pricing.py', 'layer_pricing.png'),
    ('dependence.py', 'dependence.png'),
]:
    plot = runpy.run_path(str(figure_dir / generator), run_name='__main__')
    generated = output_dir / image
    if generated.read_bytes() != (figure_dir / image).read_bytes():
        raise AssertionError(f'generated figure differs: {image}')

    if generator == 'compound_distribution.py':
        # The analytic plot assumes two equally likely severities, 100 and 300.
        assert foundations['frequency'] == 2
        assert np.array_equal(foundations['severity'], [100, 300])
        rate = foundations['frequency'] / len(foundations['severity'])
        expected = [
            sum(exp(-2 * rate) * rate ** (k - 2 * j)
                / (factorial(k - 3 * j) * factorial(j))
                for j in range(k // 3 + 1))
            for k in range(len(plot['probabilities']))
        ]
        assert np.allclose(plot['probabilities'], expected, atol=1e-14)
        assert plot['ax'].lines[0].get_xdata()[0] == foundations['expected_annual']
    elif generator == 'layer_pricing.py':
        events = foundations['events']
        assert np.array_equal(plot['losses'], events['gross_loss'].to_numpy())
        assert np.array_equal(plot['recovery'], events['layer_recovery'].to_numpy())
        bars = [patch.get_height() for patch in plot['ax'].patches]
        assert np.array_equal(bars, plot['losses'] + plot['recovery'])
    else:
        spreads = capital['correlations']['aggregate_sd'].to_numpy()
        shown_spreads = [patch.get_height() for patch in plot['axes'][0].patches]
        assert np.allclose(shown_spreads, spreads)
        tails = 100 * capital['tail']['both_events'].to_numpy()
        shown_tails = [patch.get_height() for patch in plot['axes'][1].patches]
        assert np.allclose(shown_tails, tails)
        assert np.isclose(shown_spreads[0], sqrt(16600))

    plt.close('all')
    print(f'PASS {image}: pinned bytes and displayed data match example')
