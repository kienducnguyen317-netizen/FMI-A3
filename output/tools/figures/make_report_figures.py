"""Report figures drawn from the team's own records (no invented data).
Figure 1.1: the five-stage process (team plan section 6.5 and the trade logs).
Figure 1.2: KN-004 on TradingView, cropped from data/screenshots/kn_20261203_0912_USDJPY.png and
annotated with the fill and targets from trading/trade-log/kn.csv.
Usage: python3 output/tools/figures/make_report_figures.py"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'output', 'tools', 'figures')
F = '/usr/share/fonts/truetype/liberation/'
def font(sz, bold=False): return ImageFont.truetype(F + ('LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf'), sz)
NAVY, TINT, GREY, FA, TA = (31, 56, 100), (233, 238, 246), (90, 90, 90), (47, 84, 150), (191, 120, 30)

# ---------- Figure 1.1 ----------
stages = [
    ('1 Forecast', 'FA', ['Macro drivers', 'Will the currency', 'rise or fall', 'against USD?']),
    ('2 View card', 'FA', ['Driver, direction', 'and trade rule', 'Buy only if the', 'currency should rise']),
    ('3 Zones', 'TA', ['Entry: Fibonacci,', 'support/resistance', 'Stop: ATR', 'Target: next level']),
    ('4 Checks', 'Rules', ['Reward/risk ≥ 1.5', 'Loss ≤ USD 10,000', 'No order close', 'to a release']),
    ('5 Order, review', 'Record', ['Member orders', 'Trade note and log', 'Review after', 'each release']),
]
W, H = 2060, 760
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
bw, gap, top = 340, 75, 120
x0 = (W - (5 * bw + 4 * gap)) // 2
d.text((W // 2, 45), 'FA sets the direction; TA sets the price levels', font=font(50, True), fill=NAVY, anchor='mm')
for i, (head, tag, lines) in enumerate(stages):
    x = x0 + i * (bw + gap)
    col = FA if tag == 'FA' else TA if tag == 'TA' else NAVY
    d.rounded_rectangle([x, top, x + bw, top + 530], 18, fill=TINT, outline=col, width=5)
    d.rounded_rectangle([x, top, x + bw, top + 95], 18, fill=col)
    d.rectangle([x, top + 60, x + bw, top + 95], fill=col)
    d.text((x + bw // 2, top + 48), head, font=font(40, True), fill='white', anchor='mm')
    d.text((x + bw // 2, top + 145), tag, font=font(38, True), fill=col, anchor='mm')
    for k, ln in enumerate(lines):
        d.text((x + bw // 2, top + 220 + k * 72), ln, font=font(34), fill=(30, 30, 30), anchor='mm')
    if i < 4:
        ax, ay = x + bw + 8, top + 265
        d.line([ax, ay, ax + gap - 26, ay], fill=NAVY, width=9)
        d.polygon([(ax + gap - 16, ay), (ax + gap - 40, ay - 20), (ax + gap - 40, ay + 20)], fill=NAVY)
d.text((W // 2, H - 50), 'A failed check means no order; a new forecast means a new dated card.', font=font(36), fill=GREY, anchor='mm')
im.save(os.path.join(OUT, 'fig1_1_process.png'), dpi=(200, 200))

# ---------- Figure 1.2 ----------
src = Image.open(os.path.join(ROOT, 'data/screenshots/kn_20261203_0912_USDJPY.png')).convert('RGB')
sx = src.width / 2000
TOP = 245   # below the floating drawing toolbar and the quote buttons
crop = src.crop((int(60 * sx), int(TOP * sx), int(1655 * sx), int(1045 * sx)))
d = ImageDraw.Draw(crop)
# price axis of the screenshot: 0.006404 at y=511 and 0.006195 at y=939 (full-image pixels)
def y(p): return (511 + (0.006404 - p) / (0.006404 - 0.006195) * (939 - 511) - TOP) * sx
def label(p, text, col):
    yy = y(p); d.line([(870 * sx, yy), (1330 * sx, yy)], fill=col, width=3)
    tw = d.textlength(text, font=font(int(17 * sx), True))
    d.rectangle([(150 * sx - 8, yy - 14 * sx), (150 * sx + tw + 8, yy + 14 * sx)], fill='white', outline=col, width=3)
    d.text((150 * sx, yy), text, font=font(int(17 * sx), True), fill=col, anchor='lm')
label(0.0062181, 'KN-004 buy, 09:24 ICT: 0.0062181', (20, 110, 60))
label(0.006275, 'Target 1: 0.006275 (38.2%)', TA)
label(0.006300, 'Target 2: 0.006300 (50%)', TA)
crop.save(os.path.join(OUT, 'fig1_2_kn004_zone.png'), dpi=(200, 200))
print('figures written: fig1_1_process.png, fig1_2_kn004_zone.png')

# ---------- Figure 2.1: EUR/USD and JPY/USD, 15-minute bars, around the payrolls release ----------
# Sources: data/screenshots/kn_20261208_2153_EURUSD_15m_UTC.webp and kn_20261208_2153_JPYUSD_15m_UTC.webp
# (TradingView, ICE indicative data, axis in UTC). Pixel scales read from the screenshots' own axis labels.
# Fill rate and times from trading/platform/transaction_history.csv; KN-004 entry from trading/trade-log/kn.csv.
S = 3  # upscale factor
def panel(src, x0, x1, ax0, ax1, py, px, title, marks, mask_tags=(), mask_line=()):
    im = Image.open(os.path.join(ROOT, 'data', 'screenshots', src)).convert('RGB')
    top, bot = 180, 1035
    dr = ImageDraw.Draw(im)
    for (ya, yb) in mask_tags: dr.rectangle([ax0, ya, ax1, yb], fill='white')
    for yl in mask_line:
        for yy in range(yl - 1, yl + 2):
            for xx in range(x0, x1):
                r, g, b_ = im.getpixel((xx, yy))
                if r > 200 and g > 150 and b_ > 150 and not (r > 240 and g > 240 and b_ > 240): im.putpixel((xx, yy), (255, 255, 255))
    chart = im.crop((x0, top, x1, bot)); axis = im.crop((ax0, top, ax1, bot))
    p = Image.new('RGB', (chart.width + axis.width, chart.height), 'white')
    p.paste(chart, (0, 0)); p.paste(axis, (chart.width, 0))
    p = p.resize((p.width * S, p.height * S), Image.LANCZOS)
    d = ImageDraw.Draw(p)
    X = lambda x: (x - x0) * S
    Y = lambda yy: (yy - top) * S
    # release line at 13:30 UTC = 20:30 ICT
    # TradingView centres each bar on its open time, so 13:30 UTC (20:30 ICT) is the centre of the release bar,
    # under the axis label. The line is drawn only on background pixels, so the candle and its wick stay on top.
    rx = X(px['13:30'])
    for yy in range(0, Y(985)):
        if (yy // 12) % 2: continue
        for xx in range(rx - 2, rx + 2):
            r, g, b_ = p.getpixel((xx, yy))
            if r > 225 and g > 225 and b_ > 225: p.putpixel((xx, yy), NAVY)
    d.text((rx + 14, Y(200)), 'Payrolls release', font=font(44, True), fill=NAVY, anchor='lm')
    d.text((rx + 14, Y(220)), '20:30 ICT (13:30 UTC)', font=font(40), fill=NAVY, anchor='lm')
    for kind, val, xs, text, col in marks:
        yy = Y(py(val))
        if kind == 'hline':
            for xx in range(0, X(x1), 30): d.line([(xx, yy), (xx + 16, yy)], fill=col, width=4)
            d.text((14, yy - 14), text, font=font(40, True), fill=col, anchor='lb')
        else:
            xx = X(xs)
            d.ellipse([xx - 16, yy - 16, xx + 16, yy + 16], outline=col, width=6)
            ty = Y(py(text[2]))
            for ly in range(int(yy + 18), int(ty - 40)):  # leader drawn behind the candles
                for lx in range(int(xx) - 2, int(xx) + 2):
                    r, g, b_ = p.getpixel((lx, ly))
                    if r > 225 and g > 225 and b_ > 225: p.putpixel((lx, ly), col)
            d.text((xx - 10, ty - 10), text[0], font=font(40, True), fill=col, anchor='lm')
            d.text((xx - 10, ty + 42), text[1], font=font(40, True), fill=col, anchor='lm')
    head = Image.new('RGB', (p.width, 110), 'white')
    ImageDraw.Draw(head).text((20, 55), title, font=font(52, True), fill=NAVY, anchor='lm')
    foot = Image.new('RGB', (p.width, 70), 'white')
    ImageDraw.Draw(foot).text((20, 35), 'Chart axis in UTC; ICT = UTC + 7', font=font(36), fill=GREY, anchor='lm')
    out = Image.new('RGB', (p.width, p.height + 180), 'white')
    out.paste(head, (0, 0)); out.paste(p, (0, 110)); out.paste(foot, (0, 110 + p.height))
    return out

# EUR/USD: 1.08600 at y=236, 1.08000 at y=834; 13:30 UTC at x=650, 15 minutes = 12.2 px
e_py = lambda v: 236 + (1.08600 - v) / 0.006 * (834 - 236)
eur = panel('kn_20261208_2153_EURUSD_15m_UTC.webp', 480, 905, 1590, 1655, e_py, {'13:30': 650},
            'EUR/USD: the euro jumped, then gave part back',
            [('dot', 1.08411, 650 + 19 / 15 * 12.2, ('KN-006 to KN-008 bought', '20:49 to 20:51 ICT, about 1.0841', 1.0814), (192, 0, 0))],
            mask_tags=[(250, 350)], mask_line=[305])
# JPY/USD: 0.006230 at y=238, 0.006210 at y=757; 13:30 UTC at x=840
j_py = lambda v: 238 + (0.006230 - v) / 0.000020 * (757 - 238)
jpy = panel('kn_20261208_2153_JPYUSD_15m_UTC.webp', 675, 1110, 1585, 1655, j_py, {'13:30': 841},
            'JPY/USD: the yen jumped and held its gain',
            [('hline', 0.0062181, 0, 'KN-004 bought at 0.0062181 (3 Dec), held through the release', (20, 110, 60))],
            mask_tags=[(485, 525), (695, 717)], mask_line=[497, 705])
gap = 40
fig = Image.new('RGB', (eur.width + jpy.width + gap, max(eur.height, jpy.height)), 'white')
fig.paste(eur, (0, 0)); fig.paste(jpy, (eur.width + gap, 0))
fig.save(os.path.join(OUT, 'fig2_1_payrolls_15m.png'), dpi=(200, 200))
print('figure written: fig2_1_payrolls_15m.png')
