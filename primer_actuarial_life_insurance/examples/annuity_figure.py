from pathlib import Path
import sys

# Expected annual payments per entrant, before discounting.
lines = []
for probability, style in [(0.99, ''), (0.995, ' stroke-dasharray="8 5"')]:
    points = ' '.join(
        f'{80 + 38 * year},{240 - (10000 * probability**year) * 0.015:.2f}'
        for year in range(1, 11)
    )
    lines.append(f'<polyline points="{points}" fill="none" stroke="#245c91" stroke-width="3"{style}/>')
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="540" height="300" viewBox="0 0 540 300">'
    '<rect width="540" height="300" fill="white"/>'
    '<g font-family="sans-serif" font-size="14" fill="#222">'
    '<text x="80" y="25">Expected annual income per entrant (£)'
    '</text>'
    '<path d="M80 55 V240 H475" fill="none" stroke="black"/>'
    '<text x="25" y="95">10000'
    '</text>'
    '<text x="32" y="245">0'
    '</text>'
    '<text x="112" y="260">1'
    '</text>'
    '<text x="458" y="260">10'
    '</text>'
    '<text x="220" y="285">Year end'
    '</text>'
    '<text x="260" y="50">0.5% mortality (dashed)'
    '</text>'
    '<text x="260" y="70">1% mortality (solid)'
    '</text>'
    + "".join(lines)
    + "</g></svg>"
)
Path(sys.argv[1]).write_text(svg)
