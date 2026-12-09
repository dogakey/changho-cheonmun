#!/usr/bin/env python3
"""트라이컴팩스(서브다이얼 3개) 시안. 사용: gen_daytona.py <dark|panda> <출력.svg>
9시=작은 초, 3시=요일 지침, 6시=시계 배터리 지침, 4시 반=날짜 창. 중앙 초침 없음."""
import math, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import gen_dial as g
import gen_modern as m

C, ORANGE, IVORY = g.C, g.ORANGE, g.IVORY
H, M, S, WD, DATE, BAT = 10, 9, 36, 5, 28, 62
HA, MA, SA = (H % 12) * 30 + M * .5, M * 6 + S * .1, S * 6
R = 54


def sub(cx, cy, panda):
    face = "#E9E4D4" if panda else "#101012"
    return (f'<circle cx="{cx}" cy="{cy}" r="{R+4}" fill="url(#metalh)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{face}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R*.62:.1f}" fill="none" stroke="{"#bfb9a6" if panda else "#26262a"}" stroke-width="1"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R-1.5}" fill="none" stroke="{"#9a9482" if panda else "#2c2c30"}" stroke-width="1.6"/>')


def tick(cx, cy, a, r0, r1, w, col):
    x1, y1 = cx + r0 * math.sin(math.radians(a)), cy - r0 * math.cos(math.radians(a))
    x2, y2 = cx + r1 * math.sin(math.radians(a)), cy - r1 * math.cos(math.radians(a))
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"/>'


def txt(cx, cy, a, r, t, size, col, bold=True, font="DejaVu Sans"):
    x, y = cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
    return (f'<text x="{x:.1f}" y="{y+size*.35:.1f}" font-family="{font}" font-size="{size}" '
            f'font-weight="{"bold" if bold else "normal"}" fill="{col}" text-anchor="middle">{t}</text>')


def hand(angle, body, inlay):
    left = " ".join(f"{-x if x else 0},{y}" for x, y in body)
    right = " ".join(f"{x},{y}" for x, y in body)
    ip = " ".join(f"{x},{y}" for x, y in inlay)
    return (f'<g transform="translate({C} {C}) rotate({angle})">'
            f'<polygon points="{left}" fill="#EDEDED" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<polygon points="{right}" fill="#8c8c8c" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<polygon points="{ip}" fill="{IVORY}" stroke="#444" stroke-width="0.5"/></g>')


def build(style):
    panda = style == "panda"
    ink = "#171717" if panda else IVORY
    o = m.head("#17171a", "#0c0c0d", "#050505")
    m.track(o)
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        if k in (4, 5):   # 날짜 창 양옆 지표는 유지, 4·5 사이만 비움
            pass
        o.append(g.baton(k * 30, 150, 184, 9))
    o.append(g.baton(0, 150, 184, 9, -12)); o.append(g.baton(0, 150, 184, 9, 12))
    # 9시 작은 초
    cx, cy = C - 100, C
    o.append(sub(cx, cy, panda))
    for i in range(60):
        o.append(tick(cx, cy, i * 6, R - (10 if i % 5 == 0 else 6), R - 2.5, 1.8 if i % 5 == 0 else .9, ink))
    for t, a in (("60", 0), ("20", 120), ("40", 240)):
        o.append(txt(cx, cy, a, 30, t, 11, ink))
    o.append(f'<g transform="translate({cx} {cy}) rotate({SA})"><rect x="-1.2" y="-{R-9}" width="2.4" height="{R+2}" fill="{ORANGE}"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{ORANGE}"/>')
    # 3시 요일 지침
    cx, cy = C + 100, C
    o.append(sub(cx, cy, panda))
    for i, ch in enumerate(g.WD):
        a = -120 + i * 40
        col = ("#2A55B8" if panda else "#6F95FF") if i == 5 else ("#C0281C" if panda else "#FF6A5C") if i == 6 else ink
        o.append(txt(cx, cy, a, 37, ch, 15, col, font="Noto Sans CJK KR"))
        o.append(tick(cx, cy, a, R - 8, R - 3, 1.6, ink))
    a = -120 + WD * 40
    o.append(f'<g transform="translate({cx} {cy}) rotate({a})"><polygon points="-2.4,8 0,-30 2.4,8" fill="{ORANGE}"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{ORANGE}"/>')
    # 6시 시계 배터리 지침(0~100%, 부채꼴 240도)
    cx, cy = C, C + 100
    o.append(sub(cx, cy, panda))
    for i in range(11):
        a = -120 + i * 24
        o.append(tick(cx, cy, a, R - (10 if i % 5 == 0 else 6), R - 2.5, 1.8 if i % 5 == 0 else 1, ink))
    # 0~20% 빨강 띠
    pa, pb = math.radians(-120), math.radians(-120 + 48)
    x1, y1 = cx + (R - 6) * math.sin(pa), cy - (R - 6) * math.cos(pa)
    x2, y2 = cx + (R - 6) * math.sin(pb), cy - (R - 6) * math.cos(pb)
    o.append(f'<path d="M {x1:.1f} {y1:.1f} A {R-6} {R-6} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    for t, a in (("0", -120), ("50", 0), ("100", 120)):
        o.append(txt(cx, cy, a, 34, t, 11, ink))
    o.append(f'<g transform="translate({cx} {cy}) rotate({-120 + BAT * 2.4})"><polygon points="-2.4,8 0,-34 2.4,8" fill="{ORANGE}"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{ORANGE}"/>')
    # 4시 반 날짜 창(날짜만)
    wx, wy, ww, wh = C + 92, C + 96, 56, 30
    o.append(f'<rect x="{wx-3.5}" y="{wy-3.5}" width="{ww+7}" height="{wh+7}" rx="3" fill="url(#metalh)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="1.5" fill="#0a0a0b"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="6" fill="#000" opacity=".55"/>'
             f'<text x="{wx+ww/2}" y="{wy+wh/2+8.5}" font-family="DejaVu Sans" font-size="25" font-weight="bold" fill="{IVORY}" text-anchor="middle">{DATE}</text>')
    # 바늘
    o.append(hand(HA, [(0, 30), (8, 12), (14, -36), (0, -128)], [(-4.6, -32), (0, -114), (4.6, -32)]))
    o.append(hand(MA, [(0, 30), (5, 12), (8, -44), (0, -192)], [(-2.6, -44), (0, -176), (2.6, -44)]))
    o.append(f'<circle cx="{C}" cy="{C}" r="9" fill="url(#metal)" stroke="#111" stroke-width="1"/><circle cx="{C}" cy="{C}" r="4" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    open(sys.argv[2], "w").write(build(sys.argv[1]))
    print("ok", sys.argv[2])
