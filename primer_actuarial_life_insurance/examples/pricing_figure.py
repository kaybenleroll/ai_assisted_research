# Deterministic SVG of expected in-force counts after each year.
from pathlib import Path
import sys
lines = []
for colour, p, dash in [('#245c91', .99, ''), ('#a34d1f', .97, ' stroke-dasharray="8 5"')]:
    points = ' '.join(f'{70+40*t:.1f},{260-0.18*(1000*p**t):.1f}' for t in range(11))
    lines.append(f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width="3"{dash}/>')
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="540" height="320" viewBox="0 0 540 320">'
    '<rect width="540" height="320" fill="white"/>'
    '<g font-family="sans-serif" font-size="14" fill="#222">'
    '<text x="70" y="25">Expected policies in force'
    '</text>'
    '<path d="M70 45 V260 H470" fill="none" stroke="black"/>'
    '<text x="28" y="84">1000'
    '</text>'
    '<text x="34" y="264">0'
    '</text>'
    '<text x="67" y="280">0'
    '</text>'
    '<text x="461" y="280">10'
    '</text>'
    '<text x="190" y="305">Years since issue'
    '</text>'
    '<text x="285" y="50" fill="#245c91">No lapse (solid)'
    '</text>'
    '<text x="285" y="70" fill="#a34d1f">2% lapse (dashed)'
    '</text>'
    + "".join(lines)
    + "</g></svg>"
)
Path(sys.argv[1]).write_text(svg)
