#!/usr/bin/env python3
"""시안 v7 낮 판 '그랑 컴플리케이션' — 명품 손목시계 6종 조합.
로열 오크(네이비 타피스리 격자·야광 바톤·요일/월 서브다이얼) + 노틸러스(가운데 밝은 블루 그라데이션·12시 이중 바)
+ 데이토나(서브다이얼 테 대비) + 랑에1(12시 아웃사이즈 빅데이트 두 칸) + 브레게(점 분 눈금) + 그랜드세이코(각진 도피네 바늘·폴리싱 바 인덱스).
주황(베젤색)은 6시 스몰 세컨즈 바늘에만. 브랜드 글자는 넣지 않는다.
사용: gen_grande.py <출력.svg> [YYYY MM DD 시 분 초]"""
import math, sys, datetime

C = 227
ORANGE = "#F0501E"
WD = "월화수목금토일"
LUME = "#E9F0DC"
SIL_L, SIL_D = "#F4F5F7", "#8E959E"


def pol(a, r, cx=C, cy=C):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def baton(a, r0, r1, w):
    return (f'<g transform="translate({C} {C}) rotate({a})">'
            f'<rect x="{-w/2-1.4}" y="{-r1-1.4}" width="{w+2.8}" height="{r1-r0+2.8}" rx="1" fill="url(#steel)"/>'
            f'<rect x="{-w/2+1.6}" y="{-r1+2}" width="{w-3.2}" height="{r1-r0-4}" fill="{LUME}"/></g>')


def subdial(cx, cy, r):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="url(#steel)"/>', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b1a3d"/>']
    for k in range(3, int(r), 3):   # 아쥐라주(동심원 결)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{k}" fill="none" stroke="#ffffff" stroke-width=".6" opacity=".06"/>')
    return "\n".join(o)


def dauphine(angle, tip, w, tail, lume=True):
    right = f"0,{tail} {w*.45:.1f},{tail-6} {w},{-tip*.18:.1f} 0,{-tip}"
    left = f"0,{tail} {-w*.45:.1f},{tail-6} {-w},{-tip*.18:.1f} 0,{-tip}"
    s = (f'<g transform="translate({C} {C}) rotate({angle})">'
         f'<polygon points="{left}" fill="{SIL_L}" stroke="#20242a" stroke-width="1"/>'
         f'<polygon points="{right}" fill="{SIL_D}" stroke="#20242a" stroke-width="1"/>')
    if lume:
        s += f'<polygon points="{-w*.38:.1f},{-tip*.22:.1f} 0,{-tip*.86:.1f} {w*.38:.1f},{-tip*.22:.1f} 0,{-tip*.12:.1f}" fill="{LUME}" opacity=".95"/>'
    return s + '</g>'


def build(dt):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day, mon = dt.weekday(), dt.day, dt.month
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">',
         '''<defs>
<radialGradient id="blue" cx="50%" cy="46%" r="58%"><stop offset="0" stop-color="#2a54a8"/><stop offset=".55" stop-color="#173670"/><stop offset="1" stop-color="#081633"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbfbfc"/><stop offset=".5" stop-color="#9aa1aa"/><stop offset="1" stop-color="#e6e8eb"/></linearGradient>
<pattern id="tap" width="9" height="9" patternUnits="userSpaceOnUse">
  <rect x="1.2" y="1.2" width="6.6" height="6.6" fill="#ffffff" opacity=".05"/>
  <path d="M1.2 7.8 V1.2 H7.8" fill="none" stroke="#ffffff" stroke-width=".7" opacity=".16"/>
  <path d="M7.8 1.2 V7.8 H1.2" fill="none" stroke="#000000" stroke-width=".7" opacity=".28"/>
</pattern>
<clipPath id="dialclip"><circle cx="227" cy="227" r="196"/></clipPath>
</defs>''',
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#03060e"/>',
         # 플랜지(분 점 눈금 링)
         f'<circle cx="{C}" cy="{C}" r="217" fill="#0a1734"/>',
         f'<circle cx="{C}" cy="{C}" r="217" fill="none" stroke="url(#steel)" stroke-width="1.6"/>',
         f'<circle cx="{C}" cy="{C}" r="197" fill="url(#blue)"/>',
         f'<rect width="454" height="454" fill="url(#tap)" clip-path="url(#dialclip)"/>',
         f'<circle cx="{C}" cy="{C}" r="197" fill="none" stroke="url(#steel)" stroke-width="1.4"/>']
    for i in range(60):
        x, y = pol(i * 6, 207)
        big = i % 5 == 0
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.3 if big else 1.2}" fill="{"#F4F5F7" if big else "#c9ced6"}"/>')
    # 폴리싱 바 인덱스(12시 이중 바)
    for k in range(1, 12):
        o.append(baton(k * 30, 160, 191, 9))
    for dx in (-8, 8):
        o.append(baton(0, 160, 191, 9).replace(f'translate({C} {C})', f'translate({C+dx} {C})'))
    # 12시 아웃사이즈 빅데이트(두 칸)
    d1, d2 = f"{day:02d}"
    for i, dch in enumerate((d1, d2)):
        x = C - 40 + i * 42
        o.append(f'<rect x="{x-2}" y="{C-121}" width="42" height="54" rx="2.5" fill="url(#steel)"/>'
                 f'<rect x="{x+1}" y="{C-118}" width="36" height="48" rx="1.5" fill="#f6f4ee"/>'
                 f'<rect x="{x+1}" y="{C-118}" width="36" height="7" fill="#000" opacity=".14"/>'
                 f'<text x="{x+19}" y="{C-80}" font-family="DejaVu Serif, serif" font-size="40" font-weight="bold" fill="#111" text-anchor="middle">{dch}</text>')
    # 9시 요일 서브다이얼
    cx, cy, r = C - 90, C + 10, 44
    o.append(subdial(cx, cy, r))
    for i, ch in enumerate(WD):
        a = -120 + i * 40
        x, y = pol(a, 30, cx, cy)
        col = "#8CB8FF" if i == 5 else "#FF7A6B" if i == 6 else "#E8ECF2"
        o.append(f'<text x="{x:.1f}" y="{y+4.5:.1f}" font-family="Noto Sans CJK KR, sans-serif" font-size="13" font-weight="bold" fill="{col}" text-anchor="middle">{ch}</text>')
        x1, y1 = pol(a, r - 4, cx, cy); x2, y2 = pol(a, r - 9, cx, cy)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E8ECF2" stroke-width="1.4"/>')
    o.append(f'<g transform="translate({cx} {cy}) rotate({-120 + wd*40})"><polygon points="-2.2,6 0,-38 2.2,6" fill="{SIL_L}" stroke="#20242a" stroke-width=".6"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="url(#steel)"/>')
    # 3시 월 서브다이얼(1~12월)
    cx, cy = C + 90, C + 10
    o.append(subdial(cx, cy, r))
    for k in range(12):
        a = k * 30
        if k % 3 == 0:
            x, y = pol(a, 30, cx, cy)
            o.append(f'<text x="{x:.1f}" y="{y+4.5:.1f}" font-family="DejaVu Sans, sans-serif" font-size="13" font-weight="bold" fill="#E8ECF2" text-anchor="middle">{12 if k==0 else k}</text>')
        else:
            x1, y1 = pol(a, r - 4, cx, cy); x2, y2 = pol(a, r - 11, cx, cy)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E8ECF2" stroke-width="1.8"/>')
    o.append(f'<g transform="translate({cx} {cy}) rotate({(mon % 12) * 30})"><polygon points="-2.2,6 0,-36 2.2,6" fill="{SIL_L}" stroke="#20242a" stroke-width=".6"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="url(#steel)"/>')
    # 6시 스몰 세컨즈(주황)
    cx, cy = C, C + 98
    o.append(subdial(cx, cy, r))
    for i in range(60):
        big = i % 5 == 0
        x1, y1 = pol(i * 6, r - 3, cx, cy); x2, y2 = pol(i * 6, r - (9 if big else 6), cx, cy)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#E8ECF2" stroke-width="{1.5 if big else .7}"/>')
    for t, a in (("60", 0), ("15", 90), ("30", 180), ("45", 270)):
        x, y = pol(a, 26, cx, cy)
        o.append(f'<text x="{x:.1f}" y="{y+3.8:.1f}" font-family="DejaVu Sans" font-size="10" fill="#E8ECF2" text-anchor="middle">{t}</text>')
    o.append(f'<g transform="translate({cx} {cy}) rotate({SA})"><rect x="-1.1" y="-{r-5}" width="2.2" height="{r+5}" fill="{ORANGE}"/></g>'
             f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="{ORANGE}"/>')
    # 중앙 바늘(각진 도피네 + 야광)
    o.append(dauphine(HA, 128, 10, 22))
    o.append(dauphine(MA, 196, 8, 24))
    o.append(f'<circle cx="{C}" cy="{C}" r="8" fill="url(#steel)" stroke="#20242a" stroke-width="1"/><circle cx="{C}" cy="{C}" r="2.6" fill="#20242a"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[2:]]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt))
    print("ok", sys.argv[1])
