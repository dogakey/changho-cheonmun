#!/usr/bin/env python3
"""시안 v4: 클래식을 벗어난 세 방향. 사용: gen_modern.py <skeleton|pilot|chrono> <출력.svg>"""
import math, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import gen_dial as g

C, ORANGE, IVORY = g.C, g.ORANGE, g.IVORY
pol = g.pol
H, M, S, WD, DATE = 10, 9, 36, 5, 28
HA, MA, SA = (H % 12) * 30 + M * .5, M * 6 + S * .1, S * 6

DEFS = '''<defs>
<radialGradient id="dial" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="{a}"/><stop offset="0.7" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="0.5" stop-color="#8a8a8a"/><stop offset="1" stop-color="#d8d8d8"/></linearGradient>
<linearGradient id="metalh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="0.5" stop-color="#7a7a7a"/><stop offset="1" stop-color="#e2e2e2"/></linearGradient>
</defs>'''


def head(a="#161618", b="#0b0b0c", c="#050505"):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">',
            DEFS.format(a=a, b=b, c=c), '<rect width="454" height="454" fill="#000"/>',
            f'<circle cx="{C}" cy="{C}" r="227" fill="url(#dial)"/>']


def track(o, ring=(216, 201)):
    for r in ring:
        o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="#bdbdbd" stroke-width="1.2"/>')
    for i in range(60):
        x1, y1 = pol(i * 6, ring[1]); x2, y2 = pol(i * 6, ring[0]); f = i % 5 == 0
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{IVORY if f else "#bdbdbd"}" stroke-width="{2.6 if f else 1.1}"/>')
    o.append(f'<polygon points="{C-9},{C-221} {C+9},{C-221} {C},{C-203}" fill="{ORANGE}"/>')


def sec_hand(o, tip=198, ball=True):
    o.append(f'<g transform="translate({C} {C}) rotate({SA})">'
             f'<rect x="-1.4" y="-{tip}" width="2.8" height="{tip+54}" fill="{ORANGE}"/>'
             f'<rect x="-3.2" y="18" width="6.4" height="36" fill="{ORANGE}"/>'
             + (f'<circle cx="0" cy="-150" r="6" fill="{ORANGE}"/><circle cx="0" cy="-150" r="3" fill="{IVORY}"/>' if ball else '')
             + '</g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="9" fill="url(#metal)"/><circle cx="{C}" cy="{C}" r="4" fill="{ORANGE}"/>')


def gear(cx, cy, r, n, col="#232327", edge="#5d5d64", rot=0, ruby=True):
    tip, w1, w2 = r * .12, math.pi / n * .55, math.pi / n * .30
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + math.radians(rot)
        for da, rr in ((-w1, r), (-w2, r + tip), (w2, r + tip), (w1, r)):
            pts.append(f"{cx + rr*math.sin(a+da):.1f},{cy - rr*math.cos(a+da):.1f}")
    o = [f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{edge}" stroke-width="1"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*.66:.1f}" fill="#09090a" stroke="{edge}" stroke-width="1"/>']
    for k in range(5):
        a = math.radians(rot + k * 72)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*.66*math.sin(a):.1f}" y2="{cy - r*.66*math.cos(a):.1f}" '
                 f'stroke="{col}" stroke-width="{r*.13:.1f}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*.2:.1f}" fill="url(#metal)"/>')
    if ruby:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*.1:.1f}" fill="{ORANGE}"/>')
    return "\n".join(o)


def bridge(d, w=24):
    return (f'<path d="{d}" fill="none" stroke="#74747b" stroke-width="{w+3}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#17171a" stroke-width="{w}" stroke-linecap="round"/>')


def screw(x, y, a=0):
    return (f'<circle cx="{x}" cy="{y}" r="5" fill="url(#metal)"/>'
            f'<line x1="{x-4}" y1="{y}" x2="{x+4}" y2="{y}" stroke="#222" stroke-width="1.4" transform="rotate({a} {x} {y})"/>')


def balance(cx, cy, R=34):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#8c8c93" stroke-width="5"/>',
         f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="#8c8c93" stroke-width="3"/>',
         f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="#8c8c93" stroke-width="3"/>']
    for k in range(4):
        x, y = cx + R * math.sin(math.radians(45 + 90 * k)), cy - R * math.cos(math.radians(45 + 90 * k))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{ORANGE}"/>')
    pts = []
    for i in range(0, 361 * 5, 6):
        a = math.radians(i + 20); r = 4 + 20 * i / (361 * 5)
        pts.append(f"{cx + r*math.sin(a):.1f},{cy - r*math.cos(a):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ORANGE}" stroke-width="1.1"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="url(#metal)"/>')
    return "\n".join(o)


def open_hand(angle, body, lume):
    pts = " ".join(f"{x},{y}" for x, y in body + [(-x, y) for x, y in reversed(body[1:-1])])
    ip = " ".join(f"{x},{y}" for x, y in lume)
    return (f'<g transform="translate({C} {C}) rotate({angle})">'
            f'<polygon points="{pts}" fill="#0a0a0b" fill-opacity="0.82" stroke="{IVORY}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<polygon points="{ip}" fill="{IVORY}"/></g>')


def skeleton():
    o = head("#111113", "#09090a", "#040404")
    track(o)
    # 부품층: 톱니바퀴·브리지·밸런스(시침·분침 아래, 지표 안쪽)
    o.append(gear(C - 72, C + 52, 66, 26, rot=4))
    o.append(gear(C + 70, C + 78, 40, 18, rot=9))
    o.append(gear(C + 18, C - 88, 36, 16, rot=0))
    o.append(gear(C - 78, C - 78, 22, 12, rot=3))
    o.append(bridge(f"M {C-138},{C-10} Q {C-92},{C+104} {C+8},{C+120}", 22))
    o.append(bridge(f"M {C+110},{C-30} Q {C+112},{C+60} {C+40},{C+118}", 16))
    o.append(balance(C - 6, C + 86, 30))
    for x, y, a in ((C - 138, C - 10, 20), (C + 8, C + 120, 70), (C + 110, C - 30, 110)):
        o.append(screw(x, y, a))
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        o.append(g.baton(k * 30, 150, 184, 9))
    o.append(g.baton(0, 150, 184, 9, -12)); o.append(g.baton(0, 150, 184, 9, 12))
    o.append(g.window(306, C - 24, 92, 48, WD, DATE))
    o.append(open_hand(HA, [(0, 30), (9, 10), (13, -40), (0, -142)], [(-2, -20), (0, -112), (2, -20)]))
    o.append(open_hand(MA, [(0, 30), (6, 10), (8, -60), (0, -192)], [(-1.6, -40), (0, -170), (1.6, -40)]))
    sec_hand(o)
    o.append('</svg>')
    return "\n".join(o)


def pilot():
    o = head("#1d261f", "#0f1511", "#060908")
    for r in (216, 206):
        o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{IVORY}" stroke-width="1" opacity=".7"/>')
    for i in range(60):
        x1, y1 = pol(i * 6, 206); x2, y2 = pol(i * 6, 216 if i % 5 else 216)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{IVORY}" stroke-width="{3 if i%5==0 else 1.2}" opacity=".85"/>')
    o.append(f'<polygon points="{C-10},{C-222} {C+10},{C-222} {C},{C-202}" fill="{ORANGE}"/>')
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        o.append(g.baton(k * 30, 168, 196, 13))
    for txt, a, dy in (("12", 0, 0), ("6", 180, 0), ("9", 270, 0)):
        x, y = pol(a, 150 if a != 270 else 148)
        o.append(f'<text x="{x:.1f}" y="{y+30:.1f}" font-family="DejaVu Sans Condensed, DejaVu Sans, sans-serif" font-size="84" '
                 f'font-weight="bold" fill="{IVORY}" text-anchor="middle" textLength="{96 if txt=="12" else 52}" lengthAdjust="spacingAndGlyphs">{txt}</text>')
    o.append(g.window(310, C - 22, 86, 44, WD, DATE, split=36))
    def sword(angle, w, tip, tail, lw):
        body = f"{-w},{tail} {-w},{-tip+40} 0,{-tip} {w},{-tip+40} {w},{tail}"
        return (f'<g transform="translate({C} {C}) rotate({angle})"><polygon points="{body}" fill="#ECECEC" stroke="#222" stroke-width="1"/>'
                f'<polygon points="{-w+3},{tail-8} {-w+3},{-tip+48} 0,{-tip+22} {w-3},{-tip+48} {w-3},{tail-8}" fill="{IVORY}" stroke="#555" stroke-width="0.6"/>'
                f'<rect x="{-lw}" y="{tail-4}" width="{2*lw}" height="8" fill="#222" opacity="0"/></g>')
    o.append(sword(HA, 11, 118, 24, 0))
    o.append(sword(MA, 8, 190, 24, 0))
    sec_hand(o, ball=False)
    o.append('</svg>')
    return "\n".join(o)


def subdial(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="url(#metalh)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b0b0c"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-1}" fill="none" stroke="#2c2c30" stroke-width="2"/>')


def chrono():
    o = head("#17171a", "#0c0c0d", "#050505")
    track(o)
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        o.append(g.baton(k * 30, 150, 184, 9))
    o.append(g.baton(0, 150, 184, 9, -12)); o.append(g.baton(0, 150, 184, 9, 12))
    r = 60
    # 9시: 작은 초 서브다이얼
    cx, cy = C - 96, C
    o.append(subdial(cx, cy, r))
    for i in range(60):
        a = i * 6; x1, y1 = cx + (r - (9 if i % 5 == 0 else 5)) * math.sin(math.radians(a)), cy - (r - (9 if i % 5 == 0 else 5)) * math.cos(math.radians(a))
        x2, y2 = cx + (r - 2) * math.sin(math.radians(a)), cy - (r - 2) * math.cos(math.radians(a))
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{IVORY}" stroke-width="{1.8 if i%5==0 else .9}"/>')
    for t, a in (("60", 0), ("15", 90), ("30", 180), ("45", 270)):
        x, y = cx + 36 * math.sin(math.radians(a)), cy - 36 * math.cos(math.radians(a))
        o.append(f'<text x="{x:.1f}" y="{y+4:.1f}" font-family="DejaVu Sans" font-size="11" fill="{IVORY}" text-anchor="middle">{t}</text>')
    o.append(f'<g transform="translate({cx} {cy}) rotate({SA})"><rect x="-1.2" y="-{r-8}" width="2.4" height="{r+4}" fill="{ORANGE}"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="4" fill="url(#metal)"/>')
    # 3시: 요일 지침 서브다이얼
    cx, cy = C + 96, C
    o.append(subdial(cx, cy, r))
    for i, ch in enumerate(g.WD):
        a = -120 + i * 40
        x, y = cx + 40 * math.sin(math.radians(a)), cy - 40 * math.cos(math.radians(a))
        col = "#6F95FF" if i == 5 else "#FF6A5C" if i == 6 else IVORY
        o.append(f'<text x="{x:.1f}" y="{y+5:.1f}" font-family="Noto Sans CJK KR, sans-serif" font-size="15" font-weight="bold" fill="{col}" text-anchor="middle">{ch}</text>')
        x1, y1 = cx + 53 * math.sin(math.radians(a)), cy - 53 * math.cos(math.radians(a))
        o.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="1.6" fill="{IVORY}"/>')
    a = -120 + WD * 40
    o.append(f'<g transform="translate({cx} {cy}) rotate({a})"><polygon points="-2.6,6 0,-38 2.6,6" fill="#ECECEC"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="4" fill="{ORANGE}"/>')
    # 6시: 날짜 창
    o.append(g.window(C - 46, C + 70, 92, 46, WD, DATE))
    # 바늘(중앙 초침 없음)
    o.append(g.hand(HA, [(0, 30), (8, 12), (14, -36), (0, -128)], [(-4.6, -32), (0, -114), (4.6, -32)]))
    o.append(g.hand(MA, [(0, 30), (5, 12), (8, -44), (0, -192)], [(-2.6, -44), (0, -176), (2.6, -44)]))
    o.append(f'<circle cx="{C}" cy="{C}" r="9" fill="url(#metal)"/><circle cx="{C}" cy="{C}" r="4" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    open(sys.argv[2], "w").write({"skeleton": skeleton, "pilot": pilot, "chrono": chrono}[sys.argv[1]]())
    print("ok", sys.argv[2])
