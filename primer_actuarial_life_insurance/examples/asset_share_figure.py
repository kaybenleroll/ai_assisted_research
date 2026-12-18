from pathlib import Path
import sys

# A labelled bridge: amounts are contributions to the closing asset share.
steps = [
    ("Opening share", "+£1,000", "#4878a8"),
    ("Premium", "+£200", "#4878a8"),
    ("Expenses and risk", "−£40", "#b05a45"),
    ("5% return on £1,160", "+£58", "#4878a8"),
    ("Closing share", "£1,218", "#38664b"),
]
rows = []
for index, (label, amount, colour) in enumerate(steps):
    y = 55 + index * 55
    rows.append(
        f'<rect x="20" y="{y - 22}" width="500" height="42" '
        f'rx="4" fill="{colour}"/>'
        f'<text x="32" y="{y + 5}" fill="white">{label}</text>'
        f'<text x="505" y="{y + 5}" text-anchor="end" '
        f'fill="white">{amount}</text>'
    )
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="540" height="335" '
    'viewBox="0 0 540 335" role="img" '
    'aria-labelledby="title desc">\n'
    '<title id="title">Illustrative asset-share bridge</title>\n'
    '<desc id="desc">Opening £1,000 plus premium £200 less expenses '
    'and risk £40 plus return £58 equals closing £1,218.</desc>\n'
    '<g font-family="sans-serif" font-size="17">\n'
    + '\n'.join(rows) + '\n</g>\n</svg>\n'
)
Path(sys.argv[1]).write_text(svg, encoding='utf-8')
