"""Compare catastrophe event and incurred-development inputs with examples.

This check does not cover other chart data or generated-image freshness.
"""
import ast
from pathlib import Path
import runpy

root = Path(__file__).resolve().parent.parent
source = ast.parse((root / 'figures/generate_figures.py').read_text())
def literal(name):
    for node in source.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError(f'missing chart input {name}')

cat = runpy.run_path(str(root / 'examples/catastrophe.py'))
reserve = runpy.run_path(str(root / 'examples/reserving.py'))
event_years = [cat['base']['events'].loc[cat['base']['events']['year'] == year, 'gross'].tolist()
               for year in range(1, 6)]
assert literal('event_years') == event_years
expected = literal('incurred_development')
observed = reserve['development']
for year, values in expected.items():
    assert observed.loc[year, 'incurred'].tolist() == values
print('Figure data match standalone catastrophe and reserving examples')
