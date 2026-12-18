from pathlib import Path
import sys

# Values are computed from the same fixed payments as the table.
asset_payment = 8884.87
liability_payment = 10000
rows = []
for index, rate in enumerate((0.03, 0.02)):
    asset = asset_payment / (1 + rate)
    liability = liability_payment / (1 + rate) ** 5
    y = 55 + index * 100
    rows.append(f'<text x="10" y="{y + 22}">{rate:.0%}</text>')
    for offset, value, colour, label in ((0, asset, '#286090', 'Asset'),
                                          (35, liability, '#a34720', 'Liability')):
        width = value / 25
        rows.append(f'<rect x="80" y="{y + offset}" width="{width:.1f}" height="25" fill="{colour}"/>')
        rows.append(f'<text x="{90 + width:.1f}" y="{y + offset + 18}">{label}: £{value:,.2f}</text>')
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="680" height="270" viewBox="0 0 680 270" role="img" aria-labelledby="title desc">\n'
svg += '<title id="title">Asset and liability present values</title>\n'
svg += '<desc id="desc">The liability increases more than the asset when yields fall from 3% to 2%.</desc>\n'
svg += '<rect width="680" height="270" fill="white"/><g font-family="sans-serif" font-size="15" fill="#111">\n'
svg += '<text x="10" y="25">Present value by annual yield</text>\n' + '\n'.join(rows)
svg += '</g></svg>\n'
Path(sys.argv[1]).write_text(svg, encoding='utf-8')
