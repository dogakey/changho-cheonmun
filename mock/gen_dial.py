#!/usr/bin/env python3
"""Approach S70 47mm (454x454) 시계판 시안 생성기 v2.
사용: gen_dial.py <출력.svg> [시 분 초 요일(0=월..6=일) 일]
수치는 그대로 Monkey C 구현의 기준 치수가 된다(반지름 단위 px, 중심 227,227).
"""
import math, sys

C = 227
ORANGE = "#F0501E"   # 사진 실측(화면 #FB6D34·링 #D25F3A)에서 잡은 값, 실기에서 보정
IVORY = "#EFE7D0"
SAT_BLUE = "#2A55B8"
SUN_RED = "#C0281C"
WD = "월화수목금토일"

# 기준 치수
R_RING_OUT, R_RING_IN = 216, 201     # 철도형 분 트랙
R_IDX_IN, R_IDX_OUT = 150, 184       # 시 지표(막대)
HOUR_TIP, MIN_TIP, SEC_TIP = 142, 192, 198


def pol(a, r):
    t = math.radians(a)
    return C + r * math.sin(t), C - r * math.cos(t)


def hand(angle, body, inlay):
    left = " ".join(f"{-x if x else 0},{y}" for x, y in body)
    right = " ".join(f"{x},{y}" for x, y in body)
    ytip, ybase = body[-1][1], body[0][1]
    ipts = " ".join(f"{x},{y}" for x, y in inlay)
    return (f'<g transform="translate({C} {C}) rotate({angle})">'
            f'<polygon points="{left}" fill="#EDEDED"/>'
            f'<polygon points="{right}" fill="#858585"/>'
            f'<line x1="0" y1="{ybase}" x2="0" y2="{ytip}" stroke="#222" stroke-width="0.6"/>'
            f'<polygon points="{ipts}" fill="{IVORY}" stroke="#4a4a4a" stroke-width="0.5"/>'
            f'</g>')


def baton(a, r0, r1, w, dx=0):
    return (f'<g transform="translate({C+dx} {C}) rotate({a})">'
            f'<rect x="{-w/2-1.6}" y="{-r1-1.6}" width="{w+3.2}" height="{r1-r0+3.2}" rx="1" fill="url(#metal)"/>'
            f'<rect x="{-w/2}" y="{-r1}" width="{w}" height="{r1-r0}" fill="{IVORY}"/></g>')


THEME = "black"  # black | olive
DARK = True  # 창 스타일: True=검은 창+아이보리 글자, False=흰 창+검은 글자


def day_color(wd):
    if DARK:
        return "#6F95FF" if wd == 5 else "#FF6A5C" if wd == 6 else IVORY
    return SAT_BLUE if wd == 5 else SUN_RED if wd == 6 else "#111"


def window(x, y, w, h, wd, date, split=40):
    """요일·날짜 두 칸 창. x,y=창 왼쪽 위."""
    o = [f'<rect x="{x-4}" y="{y-4}" width="{w+8}" height="{h+8}" rx="3" fill="url(#metalh)"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="{"#0a0a0b" if DARK else "#f3f1ea"}"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="7" fill="#000" opacity="{0.55 if DARK else 0.18}"/>',
         f'<line x1="{x+split}" y1="{y}" x2="{x+split}" y2="{y+h}" stroke="{"#444" if DARK else "#111"}" stroke-width="1.2"/>']
    ty = y + h / 2 + 10
    o.append(f'<text x="{x+split/2}" y="{ty}" font-family="Noto Sans CJK KR, sans-serif" font-size="28" '
             f'font-weight="bold" fill="{day_color(wd)}" text-anchor="middle">{WD[wd]}</text>')
    o.append(f'<text x="{x+split+(w-split)/2}" y="{ty+1}" font-family="DejaVu Sans, sans-serif" font-size="30" '
             f'font-weight="bold" fill="{IVORY if DARK else '#111'}" text-anchor="middle">{date}</text>')
    return "\n".join(o)


def build(h=10, m=9, s=36, wd=5, date=28):
    GR = {'black': ('#1b1b1d', '#0d0d0e', '#050505'), 'olive': ('#1d261f', '#0f1511', '#060908')}[THEME]
    ha = (h % 12) * 30 + m * 0.5
    ma = m * 6 + s * 0.1
    sa = s * 6
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">',
         ('''<defs>
<radialGradient id="dial" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="{G0}"/><stop offset="0.7" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="0.5" stop-color="#8a8a8a"/><stop offset="1" stop-color="#d8d8d8"/></linearGradient>
<linearGradient id="metalh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="0.5" stop-color="#7a7a7a"/><stop offset="1" stop-color="#e2e2e2"/></linearGradient>
</defs>''').replace('{G0}', GR[0]).replace('{G1}', GR[1]).replace('{G2}', GR[2]),
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="url(#dial)"/>']
    # 분 트랙
    for r in (R_RING_OUT, R_RING_IN):
        o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="#bdbdbd" stroke-width="1.2"/>')
    for i in range(60):
        x1, y1 = pol(i * 6, R_RING_IN)
        x2, y2 = pol(i * 6, R_RING_OUT)
        five = i % 5 == 0
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{IVORY if five else "#bdbdbd"}" stroke-width="{2.6 if five else 1.1}"/>')
    # 12시 주황 삼각(가장자리에서 안쪽으로 띄움)
    o.append(f'<polygon points="{C-9},{C-221} {C+9},{C-221} {C},{C-203}" fill="{ORANGE}"/>')
    # 시 지표
    for k in (1, 2, 4, 5, 7, 8, 10, 11):
        o.append(baton(k * 30, R_IDX_IN, R_IDX_OUT, 9))
    o.append(baton(0, R_IDX_IN, R_IDX_OUT, 9, -12))
    o.append(baton(0, R_IDX_IN, R_IDX_OUT, 9, 12))
    for txt, a in (("6", 180), ("9", 270)):
        x, y = pol(a, 163)
        o.append(f'<text x="{x:.1f}" y="{y+17:.1f}" font-family="DejaVu Sans, sans-serif" font-size="50" '
                 f'font-weight="bold" fill="{IVORY}" text-anchor="middle">{txt}</text>')
    # 3시 요일·날짜 창
    o.append(window(306, C - 24, 92, 48, wd, date))
    # 바늘
    o.append(hand(ha, [(0, 30), (8, 12), (14, -36), (0, -HOUR_TIP)], [(-4.6, -32), (0, -HOUR_TIP + 14), (4.6, -32)]))
    o.append(hand(ma, [(0, 30), (5, 12), (8, -44), (0, -MIN_TIP)], [(-2.6, -44), (0, -MIN_TIP + 16), (2.6, -44)]))
    o.append(f'<g transform="translate({C} {C}) rotate({sa})">'
             f'<rect x="-1.4" y="-{SEC_TIP}" width="2.8" height="{SEC_TIP+54}" fill="{ORANGE}"/>'
             f'<rect x="-3.2" y="18" width="6.4" height="36" fill="{ORANGE}"/>'
             f'<circle cx="0" cy="-150" r="6" fill="{ORANGE}"/>'
             f'<circle cx="0" cy="-150" r="3" fill="{IVORY}"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="9" fill="url(#metal)"/>')
    o.append(f'<circle cx="{C}" cy="{C}" r="4" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


def week_sheet():
    """요일 7칸 비교표(토=파랑, 일=빨강)."""
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 120" width="1400" height="240">',
         '''<defs><linearGradient id="metalh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset="0.5" stop-color="#7a7a7a"/><stop offset="1" stop-color="#e2e2e2"/></linearGradient></defs>''',
         '<rect width="700" height="120" fill="#0d0d0e"/>']
    for d in range(7):
        o.append(f'<g transform="translate({d*98+12} 36)">{window(4, 4, 80, 40, d, 28 + d if d < 3 else 28 + d - 31 if 28 + d > 31 else 28 + d, split=34).replace("font-size=\"28\"", "font-size=\"24\"").replace("font-size=\"30\"", "font-size=\"26\"")}</g>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    out = sys.argv[1]
    if "white" in out:
        DARK = False
    if "olive" in out:
        THEME = "olive"
    args = [int(a) for a in sys.argv[2:]]
    if out.endswith("week.svg"):
        open(out, "w").write(week_sheet())
    else:
        open(out, "w").write(build(*args) if args else build())
    print("ok", out)
