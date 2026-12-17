"""Check figure regeneration and independent curve benchmarks."""
import os
from pathlib import Path
import runpy
import numpy as np

figure_dir = Path(__file__).parent
plot = runpy.run_path(str(figure_dir / 'practical_curve.py'))
assert np.isclose(plot['curve'][100], 0.5)
assert np.isclose(plot['curve'][250], 11 / 12)
assert np.isclose(200 * (plot['curve'][250] - plot['curve'][100]), 250 / 3)
assert (Path(os.environ['EXAMPLE_OUT']) / 'practical_curve.png').read_bytes() == (figure_dir / 'practical_curve.png').read_bytes()
print('PASS practical curve: plotted values and pinned regeneration')
