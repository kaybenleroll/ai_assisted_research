"""Draw the timing of illustrative shareholder cash flows as an SVG."""

from pathlib import Path
import sys

# Amounts are £000. The zero line makes contributions and releases distinct.
flows = [("Issue", -250), ("Year 1", 40), ("Year 2", 160)]
zero_y = 140
scale = 0.6
rectangles = []
for index, (label, amount) in enumerate(flows):
    x = 70 + index * 155
    y = zero_y - max(amount, 0) * scale
    height = abs(amount) * scale
    colour = "#38714f" if amount > 0 else "#aa5541"
    value_y = y - 10 if amount > 0 else y + height + 20
    rectangles.append(
        f'<rect x="{x}" y="{y}" width="80" height="{height}" fill="{colour}"/>'
        f'<text x="{x + 40}" y="{value_y}" text-anchor="middle">{amount:+}</text>'
        f'<text x="{x + 40}" y="322" text-anchor="middle">{label}</text>'
    )
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="520" height="345" '
    'viewBox="0 0 520 345" role="img" aria-labelledby="title desc">\n'
    '<title id="title">Shareholder cash-flow timing</title>\n'
    '<desc id="desc">Cash flows in thousands of pounds are minus 250 at '
    'issue, plus 40 at year one and plus 160 at year two.</desc>\n'
    '<g font-family="sans-serif" font-size="17" fill="#202020">\n'
    '<text x="20" y="27">Cash to shareholders (£000)</text>\n'
    f'<line x1="30" y1="{zero_y}" x2="500" y2="{zero_y}" '
    'stroke="#202020" stroke-width="2"/>\n'
    + '\n'.join(rectangles) + '\n</g>\n</svg>\n'
)
Path(sys.argv[1]).write_text(svg, encoding="utf-8")
