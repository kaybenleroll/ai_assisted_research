"""Draw a small, dependency-free chart for the synthetic mortality example."""
from pathlib import Path
import sys

svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300" role="img" aria-labelledby="title desc">
<title id="title">Synthetic mortality rates by age</title>
<desc id="desc">Crude central rates are 0.8, 1.2 and 1.0 percent at ages 40, 41 and 42. The smoothed rate at age 41 is 1.0 percent.</desc>
<rect width="640" height="300" fill="white"/>
<g font-family="sans-serif" fill="#172a3a" font-size="16">
<text x="25" y="30" font-size="20">Synthetic central mortality rates</text>
<text x="25" y="55">Percentage per person-year</text>
<path d="M145 235 H600 M145 85 V235" stroke="#172a3a" fill="none"/>
<text x="110" y="241">0</text><text x="96" y="166">0.6</text><text x="96" y="91">1.2</text>
<rect x="195" y="135" width="65" height="100" fill="#28648d"/>
<rect x="330" y="85" width="65" height="150" fill="#28648d"/>
<rect x="465" y="110" width="65" height="125" fill="#28648d"/>
<path d="M320 110 H405" stroke="#b13d24" stroke-width="4" stroke-dasharray="7 4"/>
<text x="205" y="130">0.8</text><text x="340" y="80">1.2</text><text x="475" y="105">1.0</text>
<text x="215" y="260">40</text><text x="350" y="260">41</text><text x="485" y="260">42</text>
<text x="145" y="285">Blue: crude; dashed red at 41: smoothed 1.0%</text>
</g></svg>'''

Path(sys.argv[1]).write_text(svg + '\n', encoding='utf-8')
