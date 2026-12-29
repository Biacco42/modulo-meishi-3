#!/usr/bin/env python3
"""Draw the figures of the assembly guide (docs/assembly.md) as SVG.

Usage: python3 scripts/draw_assembly_figures.py

Writes docs/assembly/{overview,devboard,clip,back}.svg. Positions are the board
coordinates of docs/spec.md (mm, origin at the top left of the front side), copied
into the constants below: change them here if parts move on the board.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assembly"
S = 10  # SVG units per mm

BOARD_W, BOARD_H, BOARD_R = 91, 55, 3
HOLES = [(3, 3), (88, 3), (3, 52), (88, 52)]
DEV = (42.36, 0, 40.64, 17.78)  # x, y, w, h
CUTOUT = (56.06, 5.9, 10.7, 3.5, 1.0)
PADS_L = [(42.36, 5.08 + 2.54 * i) for i in range(5)]
PADS_B = [(44.90 + 2.54 * i, 17.78) for i in range(15)]
PADS_R = [(83.00, 2.54 + 2.54 * i) for i in range(6)]
BATTERY = (7, 27.5, 10.5, 44.5)  # centre x, centre y, diameter, length
CLIP_HOLES = [6.2, 13.8, 41.2, 48.8]  # y, all at the battery centre x
SW5_PINS = [(20.9, 1.5), (23, 0.8), (25, 0.8), (27, 0.8), (29.1, 1.5)]  # x, drill; y = 8
KEYS = [23.00, 42.05, 61.10, 80.15]  # centre x; y = 40
FEET, FOOT_D = [(14, 8), (80, 8), (14, 48), (80, 48)], 10  # centres, largest diameter

GREEN, GREEN2, SILK, GOLD = "#24613f", "#1b4a30", "#ffffff", "#dcb04f"
INK, MUTED, LINE = "#1f2937", "#6b7280", "#9ca3af"
C1, C2, C3, C4 = "#c2410c", "#1d4ed8", "#a21caf", "#0f766e"  # one colour per step
FONT = "'Hiragino Sans','Noto Sans JP','Yu Gothic',Meiryo,sans-serif"


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.items, self.dx, self.dy = w, h, [], 0, 0
        self.title = title

    def add(self, s):
        self.items.append(s)

    def x(self, v):
        return round((v + self.dx) * S, 2)

    def y(self, v):
        return round((v + self.dy) * S, 2)

    def rect(self, x, y, w, h, r=0, fill="none", stroke="none", sw=1.5, extra=""):
        self.add(f'<rect x="{self.x(x)}" y="{self.y(y)}" width="{w*S:.2f}" height="{h*S:.2f}" rx="{r*S:.2f}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def circle(self, x, y, r, fill="none", stroke="none", sw=1.5, extra=""):
        self.add(f'<circle cx="{self.x(x)}" cy="{self.y(y)}" r="{r*S:.2f}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{sw}" {extra}/>')

    def line(self, *pts, stroke=INK, sw=2, extra=""):
        p = " ".join(f"{self.x(a)},{self.y(b)}" for a, b in pts)
        self.add(f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
                 f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def leader(self, a, b, color):
        self.line(a, b, stroke="#fff", sw=6)
        self.line(a, b, stroke=color, sw=2.5)

    def poly(self, *pts, fill="none", stroke="none", sw=1.5):
        p = " ".join(f"{self.x(a)},{self.y(b)}" for a, b in pts)
        self.add(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')

    def text(self, x, y, s, size=20, fill=INK, anchor="start", weight=400):
        self.add(f'<text x="{self.x(x)}" y="{self.y(y)}" font-size="{size}" fill="{fill}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')

    def badge(self, x, y, n, color):
        self.circle(x, y, 1.75, fill=color, stroke="#fff", sw=2.5)
        self.text(x, y + 0.78, n, 22, "#fff", "middle", 700)

    def arrow(self, a, b, color=INK, sw=2.5):
        import math
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        h = 1.3
        self.line(a, (b[0] - h * .8 * math.cos(t), b[1] - h * .8 * math.sin(t)), stroke=color, sw=sw)
        self.poly(b, *[(b[0] - h * math.cos(t + k), b[1] - h * math.sin(t + k)) for k in (.42, -.42)], fill=color)

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.items)
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w*S:g} {self.h*S:g}" '
            f'width="{self.w*S:g}" height="{self.h*S:g}" font-family="{FONT}" role="img">\n'
            f"<title>{self.title}</title>\n"
            f'<rect width="100%" height="100%" rx="12" fill="#fff"/>\n{body}\n</svg>\n', encoding="utf-8")
        print("wrote", (OUT / name).relative_to(OUT.parent.parent))


def board(f, back=False):
    m = (lambda x, w=0: BOARD_W - x - w) if back else (lambda x, w=0: x)
    f.rect(0, 0, BOARD_W, BOARD_H, BOARD_R, GREEN)
    for x, y in HOLES:
        f.circle(m(x), y, 1.1, "#fff")
    x, y, w, h, r = CUTOUT
    f.rect(m(x, w), y, w, h, r, "#fff")
    return m


def dev_board(f):
    x, y, w, h = DEV
    f.rect(x, y, w, h, 0.3, "#1f2430", "#0b0e14")
    f.rect(x + 0.9, 0.7, 26.2, 9.2, 0.4, "#c9ced6", "#8b93a1")     # radio module
    f.rect(x + 0.9, 0.7, 26.2, 3.0, 0.4, "#5b6472")                 # its antenna end
    f.rect(x + 28.85, 0, 9.0, 7.0, 0.8, "#d5d9df", "#8b93a1")       # USB-C, flush with the edge
    for px, py in PADS_L + PADS_R:
        f.circle(px, py, 0.5, "#fff", GOLD, 5)
    for px, py in PADS_B:
        f.circle(px, py, 0.5, "#fff", GOLD, 5)


def dev_pads(f):
    for px, py in PADS_L:
        f.rect(px - 1.5, py - 0.8, 2.8, 1.6, 0, GOLD)
    for px, py in PADS_R:
        f.rect(px - 1.3, py - 0.8, 2.8, 1.6, 0, GOLD)
    for px, py in PADS_B:
        f.rect(px - 0.8, py - 1.3, 1.6, 2.8, 0, GOLD)


def slide_switch(f):
    f.rect(20.7, 5.85, 8.6, 4.3, 0.3, "#e5e7eb", "#6b7280")
    f.rect(23.0, 7.0, 4.0, 2.0, 0.2, "#4b5563")
    f.rect(25.2, 6.8, 1.8, 2.4, 0.2, "#111827")
    f.text(17.5, 8.5, "OFF", 15, SILK, "middle", 600)
    f.text(32, 8.5, "ON", 15, SILK, "middle", 600)


def battery(f):
    cx, cy, d, l = BATTERY
    top, bot = cy - l / 2, cy + l / 2
    f.rect(cx - 1.9, top, 3.8, 1.2, 0.3, "#d1d5db", "#6b7280")
    f.rect(cx - d / 2, top + 0.9, d, l - 0.9, 0.7, "#475569", "#1e293b")
    f.rect(cx - d / 2, top + 0.9, d, 9, 0.7, "#d97706", "#1e293b")
    f.text(cx, 20.6, "＋", 34, "#fff", "middle", 700)
    f.text(cx, 38.4, "−", 34, "#fff", "middle", 700)
    for y0, plate in ((4.6, 4.5), (45.2, 50.0)):
        f.rect(cx - 5.7, y0 + 2.2 if plate < 10 else y0 - 2.2, 1.1, 5.4, 0.4, "#d1d5db", "#6b7280")
        f.rect(cx + 4.6, y0 + 2.2 if plate < 10 else y0 - 2.2, 1.1, 5.4, 0.4, "#d1d5db", "#6b7280")
        f.rect(cx - 3.75, plate, 7.5, 0.7, 0.2, "#d1d5db", "#6b7280")


def overview():
    f = Fig(103, 79, "meishi 3 の完成図と、部品を付ける順番")
    f.dx, f.dy = 6, 12
    board(f)
    dev_pads(f)
    dev_board(f)
    slide_switch(f)
    battery(f)
    f.text(27, 20.4, "meishi 3", 34, SILK, "middle", 600)
    f.text(27, 24, "rev 1.0", 18, SILK, "middle", 400)
    for i, cx in enumerate(KEYS):
        f.rect(cx - 9, 31, 18, 18, 1.6, "#e7e5e4", "#a8a29e", 2)
        f.rect(cx - 6.6, 32.2, 13.2, 13.6, 1.4, "#f8f7f6", "#d6d3d1", 1.5)
        f.text(cx, 40, f"SW{i+1}", 19, "#57534e", "middle", 600)
    top = -5.4
    f.leader((62.7, top + 1.6), (62.7, 2), C1)
    f.badge(49.5, top, "1", C1)
    f.text(52.2, top + 0.8, "開発基板（U1）", 21, INK, weight=600)
    f.leader((25, top + 1.6), (25, 5.8), C2)
    f.badge(16.5, top, "2", C2)
    f.text(19.2, top + 0.8, "電源スイッチ（SW5）", 21, INK, weight=600)
    y = 60.5
    f.leader((7, 50.7), (7, y - 1.7), C3)
    f.badge(7, y, "3", C3)
    f.text(9.7, y + 0.8, "電池クリップ × 2（BT1）", 21, INK, weight=600)
    f.leader((51.6, 47.2), (51.6, y - 1.7), C4)
    f.badge(51.6, y, "4", C4)
    f.text(54.3, y + 0.8, "キースイッチ × 4（SW1〜SW4）", 21, INK, weight=600)
    f.text(45.5, 65.2, "数字は付ける順番。電池とキーキャップは最後に付ける", 18, MUTED, "middle")
    f.save("overview.svg")


def devboard():
    f = Fig(77, 60, "開発基板の合わせ方と、はんだの付け方")
    f.dx, f.dy = -24, 10
    # part of the board around the dev board
    f.add(f'<clipPath id="c"><rect x="{f.x(27)}" y="{f.y(-0.8)}" width="{67*S}" height="{25.4*S}"/></clipPath><g clip-path="url(#c)">')
    board(f)
    dev_pads(f)
    dev_board(f)
    f.add("</g>")
    f.line((29, 0), (94.5, 0), stroke=C1, sw=2.5, extra='stroke-dasharray="9 6"')
    f.text(29, -2.6, "上辺どうしをぴったり揃える", 21, C1, weight=700)
    f.arrow((41, -2.0), (41, -0.2), C1)
    f.text(57.5, 8.0, "無線モジュール", 17, "#1f2937", "middle")
    f.text(56.4, 2.9, "アンテナ（金属を近づけない）", 15, "#fff", "middle")
    f.text(75.7, 4.5, "USB-C", 18, "#1f2937", "middle", 600)
    f.text(62.7, 14.2, "部品の面を上に", 20, "#fff", "middle", 600)
    for (x, y), n, tx in ((PADS_L[0], "A", 34.6), (PADS_R[5], "B", 90.6)):
        f.circle(x, y, 1.75, stroke=C1, sw=5)
        f.badge(tx, y, n, C1)
        f.line((tx + (1.8 if tx < x else -1.8), y), (x + (-2 if tx < x else 2), y), stroke="#fff", sw=2.5)
    f.text(27, 28.2, "A と B を先に 1 か所ずつはんだ付けして、位置を確かめてから残りを付ける", 20, INK, weight=600)
    # cross-section of one pad
    f.dx, f.dy = 3, 42
    f.text(0, 3.4, "パッドの断面", 19, MUTED, weight=600)
    f.rect(16, 11, 34, 4, 0, GREEN, GREEN2)
    f.rect(16, 6.2, 17, 4, 0, "#1f2430", "#0b0e14")
    f.rect(27.8, 10.35, 11.2, 0.65, 0, GOLD, "#a67c1e", 1)
    f.rect(32.3, 6.2, 0.7, 4, 0, GOLD, "#a67c1e", 1)
    f.poly((33, 6.6), (33.7, 8.2), (35.4, 9.6), (38.6, 10.35), (33, 10.35), fill="#b8c0cc", stroke="#6b7280")
    f.text(24, 8.9, "開発基板", 17, "#fff", "middle")
    f.text(31, 13.7, "meishi 3", 17, "#fff", "middle")
    f.poly((36.2, 9.6), (43.6, 2.2), (45.4, 3.6), (37.6, 10.1), fill="#9ca3af", stroke="#4b5563")
    f.text(46.6, 3.6, "はみ出したパッドと側面の", 19)
    f.text(46.6, 6.4, "くぼみを一緒に温めて、", 19)
    f.text(46.6, 9.2, "はんだを流す", 19)
    f.save("devboard.svg")


def one_clip(f, x, flip, color="#cbd5e1"):
    """Side view; the end plate stands at x, the arms reach towards the cell (flip = -1: to the left)."""
    k = -1 if flip else 1
    base = 14.0
    f.rect(min(x, x + k * 10), base - 0.6, 10, 0.6, 0, color, "#475569")
    f.rect(min(x, x + k * 0.6), 0.9, 0.6, base - 0.9, 0.2, color, "#475569")
    f.poly((x + k * .6, 5.6), (x + k * 1.5, 6.5), (x + k * 1.5, 7.9), (x + k * .6, 8.8), fill="#94a3b8", stroke="#475569")
    f.rect(min(x + k * 4, x + k * 9.6), 2.4, 5.6, base - 3.0, 0.8, color, "#475569", 1.5, 'fill-opacity="0.55"')
    for hx in (1.7, 9.3):
        f.rect(x + k * hx - 0.45, base, 0.9, 5.0, 0.3, color, "#475569")


def clip():
    f = Fig(88, 57, "電池クリップの向き")
    f.dx, f.dy = 22, 12
    left, right = 0.0, 46.0
    f.rect(-9, 14, right + 18, 3.2, 0, GREEN, GREEN2)
    # cell
    f.rect(1.5, 5.3, 1.4, 3.8, 0.3, "#d1d5db", "#6b7280")
    f.rect(2.6, 1.9, right - 4.1, 10.6, 0.8, "#475569", "#1e293b")
    f.rect(2.6, 1.9, 9.5, 10.6, 0.8, "#d97706", "#1e293b")
    f.text(16.6, 8.5, "＋", 32, "#fff", "middle", 700)
    f.text(30.4, 8.5, "−", 32, "#fff", "middle", 700)
    f.text(23.4, 8.0, "単4形", 20, "#fff", "middle", 600)
    one_clip(f, left, False)
    one_clip(f, right, True)
    f.text(-20.5, -8.2, "横から見た図", 19, MUTED, weight=600)
    f.text(23.3, -5.2, "突起の付いた板は外側。突起は電池に向ける", 22, C3, "middle", 700)
    f.arrow((3.5, -4.2), (0.3, 0.6), C3)
    f.arrow((42.5, -4.2), (45.7, 0.6), C3)
    f.text(-20.5, 9.2, "基板の上側", 18, INK, weight=600)
    f.text(-20.5, 11.8, "（電源スイッチの側）", 15, MUTED)
    f.text(51.5, 9.2, "基板の下側", 18, INK, weight=600)
    f.text(23.3, 22.6, "足は表から差し込み、裏ではんだ付けする", 19, INK, "middle")
    # wrong
    f.dx, f.dy = 3, 38
    f.rect(0, 0, 82, 16.5, 1, "#fef2f2", "#fca5a5")
    f.text(2.2, 6.2, "✕", 46, "#dc2626", weight=700)
    f.add(f'<g transform="translate({f.x(12)} {f.y(1.4)}) scale(0.62)">')
    keep, f.dx, f.dy = (f.dx, f.dy), 0, 0
    f.rect(0, 14, 25, 3.2, 0, GREEN, GREEN2)
    one_clip(f, 19, True)
    f.add("</g>")
    f.dx, f.dy = keep
    f.text(12, 15.2, "← 基板の端", 14, MUTED)
    f.text(32, 7.2, "逆向き（板が内側、腕が外側）に付けると、電池が", 19)
    f.text(32, 10.2, "入らない。はんだ付けの前に向きを確かめる", 19)
    f.save("clip.svg")


def back():
    f = Fig(103, 80, "裏から見た、はんだ付けする場所とゴム足の位置")
    f.dx, f.dy = 6, 12
    m = board(f, back=True)
    f.text(m(61.4), 12.4, "3V3 DIO CLK GND", 11, SILK, "middle", 600)

    def pad(x, y, r, d, color=None):
        if color:
            f.circle(m(x), y, r + 0.5, "#fff")
            f.circle(m(x), y, r + 0.32, color)
        f.circle(m(x), y, r - 0.3, GOLD)
        f.circle(m(x), y, d / 2 - 0.15, "#fff")

    f.rect(m(30.55), 6.05, 11.1, 3.9, 1.95, C2, "#fff", 3)
    for x, d in SW5_PINS:
        pad(x, 8, 1.05 if d > 1 else 0.8, d)
    for y in CLIP_HOLES:
        pad(BATTERY[0], y, 1.5, 1.9, C3)
    for cx in KEYS:
        for px, r in ((cx, 2.0), (cx - 5.08, 0.85), (cx + 5.08, 0.85)):
            f.circle(m(px), 40, r, "#fff")
        pad(cx + 2.54, 34.92, 1.1, 1.5, C4)
        pad(cx - 3.81, 37.46, 1.1, 1.5, C4)
    for x, y in FEET:
        f.circle(m(x), y, FOOT_D / 2, "#ffffff", "#ffffff", 3, 'fill-opacity="0.16" stroke-dasharray="8 6"')
        f.text(m(x), y + 0.6, "ゴム足", 17, SILK, "middle", 600)
    f.text(45.5, 24, "裏から見た図", 24, SILK, "middle", 600)
    f.text(45.5, 27.6, "（色の付いた 17 か所をはんだ付けする）", 18, SILK, "middle")
    f.leader((m(25), -3.5), (m(25), 5.7), C2)
    f.badge(m(25) - 12.6, -5.3, "2", C2)
    f.text(m(25) - 10, -4.5, "電源スイッチ 5 か所", 20, INK, weight=600)
    y = 60.5
    f.leader((m(7), 50.7), (m(7), y - 1.7), C3)
    f.badge(m(7), y, "3", C3)
    f.text(m(7) - 2.7, y + 0.8, "電池クリップ 4 か所", 20, INK, "end", 600)
    f.badge(6.5, y, "4", C4)
    f.text(9.2, y + 0.8, "キースイッチ 2 か所 × 4", 20, INK, weight=600)
    f.text(45.5, 65.2, "白い穴は位置決めと固定用なので、はんだ付けしない", 18, MUTED, "middle")
    f.save("back.svg")


if __name__ == "__main__":
    overview()
    devboard()
    clip()
    back()
