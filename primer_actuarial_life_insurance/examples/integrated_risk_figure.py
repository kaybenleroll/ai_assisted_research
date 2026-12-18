"""Draw eligible backing and a delayed reinsurance receivable."""

from pathlib import Path
import sys

# Before the injection, cash and bond count towards the stipulated target.
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="650" height="220"
 viewBox="0 0 650 220" role="img" aria-labelledby="title desc">
<title id="title">Eligible backing and the delayed receivable</title>
<desc id="desc">Cash of 82 and bond of 20 make eligible backing of 102.
The delayed receivable of 32 increases nominal assets to 134. Against the
stipulated 120 target, eligible backing is 18 short before any injection.
Amounts are thousands of pounds.</desc>
<g font-family="sans-serif" font-size="16" fill="#202020">
<text x="20" y="28">Before injection (£000)</text>
<rect x="20" y="50" width="328" height="42" fill="#4878a8"/>
<rect x="348" y="50" width="80" height="42" fill="#38664b"/>
<rect x="428" y="50" width="128" height="42" fill="#b05a45"/>
<text x="184" y="76" text-anchor="middle" fill="white">Cash 82</text>
<text x="388" y="76" text-anchor="middle" fill="white">Bond 20</text>
<text x="492" y="69" text-anchor="middle" fill="white">Recovery</text>
<text x="492" y="87" text-anchor="middle" fill="white">due 32</text>
<text x="20" y="125">Eligible cash and bond: 102</text>
<text x="20" y="150">Management target: 120; injection: 18</text>
<text x="20" y="175">Nominal assets including receivable: 134</text>
<text x="20" y="200">This is a stipulated eligibility rule, not a regulatory capital measure.</text>
</g></svg>
'''
Path(sys.argv[1]).write_text(svg, encoding="utf-8")
