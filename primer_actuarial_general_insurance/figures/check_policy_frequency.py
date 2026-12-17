"""Check policy frequency figure bytes and independently enumerated data."""
from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
import runpy

import matplotlib
matplotlib.use("Agg")
import numpy as np

figure_dir = Path(__file__).parent
with redirect_stdout(StringIO()):
    plot = runpy.run_path(str(figure_dir / "policy_frequency.py"))

# Covered days are independently enumerated from the fixture rules. Each
# deductible group has 75 reported claims, and 2024 has 366 days.
days = np.array([19314, 19077, 19138, 19199])
expected = 75 * 366 / days
assert np.allclose(plot["experience"]["frequency"], expected, atol=1e-12)
assert np.allclose([bar.get_height() for bar in plot["ax"].patches], expected, atol=1e-12)
generated = Path(os.environ["EXAMPLE_OUT"]) / "policy_frequency.png"
assert generated.read_bytes() == (figure_dir / "policy_frequency.png").read_bytes()
print("PASS policy_frequency.png: pinned bytes and independent values")
