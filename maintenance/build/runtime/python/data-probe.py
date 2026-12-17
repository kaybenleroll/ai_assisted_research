"""Offline probe of the pinned pandas example runtime."""
import pandas as pd

assert pd.__version__ == "2.3.3"
data = pd.DataFrame({"segment": ["a", "a", "b"], "claims": [1, 2, 4]})
assert data.groupby("segment")["claims"].sum().to_dict() == {"a": 3, "b": 4}
print("python-data probe: pandas", pd.__version__)
