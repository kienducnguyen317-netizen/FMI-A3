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
