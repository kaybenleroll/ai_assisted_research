"""Draw the two-period fund tree and maturity guarantee top-ups."""

from pathlib import Path
import sys

svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="650" height="275"
 viewBox="0 0 650 275" role="img" aria-labelledby="title desc">
<title id="title">Two-period fund and guarantee tree</title>
<desc id="desc">The fund starts at 100. After one year it is 120 or 80.
After two years it is 144, 96 or 64. The guarantee floor is 100, so the
respective top-ups are 0, 4 and 36.</desc>
<g stroke="#526a80" stroke-width="2" fill="none">
<path d="M110 135 L300 65 M110 135 L300 205 M300 65 L485 30
 M300 65 L485 135 M300 205 L485 135 M300 205 L485 240"/>
</g>
<g font-family="sans-serif" font-size="17" fill="#202020">
<text x="20" y="27">Fund and maturity top-up (£)</text>
<text x="45" y="140">100</text>
<text x="302" y="66">120</text>
<text x="302" y="210">80</text>
<text x="490" y="35">144: top-up 0</text>
<text x="490" y="140">96: top-up 4</text>
<text x="490" y="245">64: top-up 36</text>
<text x="45" y="267">Issue</text>
<text x="280" y="267">Year 1</text>
<text x="490" y="267">Year 2</text>
</g></svg>
'''
Path(sys.argv[1]).write_text(svg, encoding="utf-8")
