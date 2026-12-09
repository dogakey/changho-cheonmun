#!/usr/bin/env python3
"""낮 판 재설계 v8. 한 시계의 문법만 따른다.
A 'silver': 그랜드세이코식 — 은백색 결 다이얼, 면을 깎은 바 인덱스·도피네 바늘(그림자), 3시 요일·날짜 창, 주황 초침.
B 'lange' : 랑에1식 비대칭 — 아이보리 실버, 왼쪽 메인 다이얼(금색 로마 숫자), 오른쪽 위 빅데이트, 오른쪽 요일 창, 오른쪽 아래 스몰 세컨즈(주황).
구현 메모: 결·그림자는 정적 배경 이미지에 굽고, 바늘 그림자는 바늘 모양을 어긋나게 한 번 더 그려서 낸다.
사용: gen_day2.py <silver|lange> <출력.svg> [YYYY MM DD 시 분 초]"""
import math, sys, datetime

C = 227
ORANGE = "#F0501E"
WD = "월화수목금토일"


def pol(a, r, cx=C, cy=C):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


DEFS = '''<defs>
<radialGradient id="silver" cx="45%" cy="38%" r="70%"><stop offset="0" stop-color="#F6F5F1"/><stop offset=".6" stop-color="#E4E2DC"/><stop offset="1" stop-color="#C9C6BE"/></radialGradient>
<radialGradient id="ivory" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#F1ECDF"/><stop offset=".7" stop-color="#E2DBCA"/><stop offset="1" stop-color="#CFC6B1"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9aa0a8"/><stop offset="1" stop-color="#e9ebee"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4DE9C"/><stop offset=".5" stop-color="#B08433"/><stop offset="1" stop-color="#E7C878"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".16"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.6" dy="2.2" stdDeviation="1.2" flood-color="#000" flood-opacity=".28"/></filter>
<filter id="shh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2.6" dy="3.4" stdDeviation="1.8" flood-color="#000" flood-opacity=".30"/></filter>
<clipPath id="dial"><circle cx="227" cy="227" r="218"/></clipPath>
</defs>'''


def faceted(angle, half, light, dark, edge, cx=C, cy=C, flt="shh"):
    """좌우 대칭 다각형(반쪽 좌표)을 두 면으로 칠하고 가운데 능선을 넣는다."""
    l = " ".join(f"{-x},{y}" for x, y in half)
    r = " ".join(f"{x},{y}" for x, y in half)
    y0, y1 = half[0][1], half[-1][1]
    return (f'<g transform="translate({cx} {cy}) rotate({angle})" filter="url(#{flt})">'
            f'<polygon points="{l}" fill="{light}" stroke="{edge}" stroke-width=".7" stroke-linejoin="round"/>'
            f'<polygon points="{r}" fill="{dark}" stroke="{edge}" stroke-width=".7" stroke-linejoin="round"/>'
            f'<line x1="0" y1="{y0}" x2="0" y2="{y1}" stroke="{edge}" stroke-width=".5" opacity=".6"/></g>')


def bar(angle, r0, r1, w, dx=0):
    hw = w / 2
    return (f'<g transform="translate({C+dx} {C}) rotate({angle})" filter="url(#sh)">'
            f'<polygon points="{-hw},{-r0} {-hw},{-r1} 0,{-r1-2} 0,{-r0+2}" fill="#FDFDFD" stroke="#6d7178" stroke-width=".6"/>'
            f'<polygon points="{hw},{-r0} {hw},{-r1} 0,{-r1-2} 0,{-r0+2}" fill="#AEB2B9" stroke="#6d7178" stroke-width=".6"/></g>')


def silver(dt):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day = dt.weekday(), dt.day
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">', DEFS,
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#0a0a0b"/>',
         f'<circle cx="{C}" cy="{C}" r="218" fill="url(#silver)"/>',
         f'<rect width="454" height="454" fill="#808080" filter="url(#grain)" clip-path="url(#dial)"/>']
    # 인쇄 분 눈금(가늘게)
    for i in range(60):
        f5 = i % 5 == 0
        x1, y1 = pol(i * 6, 204 if f5 else 207); x2, y2 = pol(i * 6, 213)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{"#33363b" if f5 else "#7a7d82"}" stroke-width="{1.5 if f5 else .7}"/>')
    # 면을 깎은 바 인덱스(3시는 창)
    for k in (1, 2, 4, 5, 6, 7, 8, 9, 10, 11):
        o.append(bar(k * 30, 158, 196, 10 if k % 3 else 12))
    o.append(bar(0, 158, 198, 8, -7)); o.append(bar(0, 158, 198, 8, 7))
    # 3시 요일·날짜 창
    wx, wy, ww, wh = C + 104, C - 20, 80, 40
    dc = "#2A55B8" if wd == 5 else "#B3261E" if wd == 6 else "#26292e"
    o.append(f'<rect x="{wx-2.5}" y="{wy-2.5}" width="{ww+5}" height="{wh+5}" rx="2" fill="url(#steel)" filter="url(#sh)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="1" fill="#FBFAF6"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="5" fill="#000" opacity=".10"/>'
             f'<line x1="{wx+33}" y1="{wy+6}" x2="{wx+33}" y2="{wy+wh-6}" stroke="#b9bcc2" stroke-width=".8"/>'
             f'<text x="{wx+16.5}" y="{wy+wh/2+8.5}" font-family="Noto Serif CJK KR" font-weight="600" font-size="23" fill="{dc}" text-anchor="middle">{WD[wd]}</text>'
             f'<text x="{wx+33+23.5}" y="{wy+wh/2+9.5}" font-family="Noto Serif Display, P052, serif" font-weight="600" font-size="28" fill="#26292e" text-anchor="middle">{day}</text>')
    # 도피네 바늘
    o.append(faceted(HA, [(0, 22), (4.2, 18), (7.2, -20), (0, -130)], "#FFFFFF", "#9EA3AB", "#5e636b"))
    o.append(faceted(MA, [(0, 26), (3.4, 22), (5.8, -24), (0, -201)], "#FFFFFF", "#9EA3AB", "#5e636b"))
    # 초침(주황, 가늘게)
    o.append(f'<g transform="translate({C} {C}) rotate({SA})" filter="url(#sh)"><rect x="-.8" y="-206" width="1.6" height="246" fill="{ORANGE}"/>'
             f'<ellipse cx="0" cy="30" rx="3.6" ry="8" fill="{ORANGE}"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="6" fill="url(#steel)" stroke="#5e636b" stroke-width=".6"/><circle cx="{C}" cy="{C}" r="2" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


def lange(dt):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day = dt.weekday(), dt.day
    MX, MY, MR = C - 34, C + 14, 148          # 메인 다이얼
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">', DEFS,
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#0a0a0b"/>',
         f'<circle cx="{C}" cy="{C}" r="218" fill="url(#ivory)"/>',
         f'<rect width="454" height="454" fill="#808080" filter="url(#grain)" clip-path="url(#dial)" opacity=".7"/>']
    # 메인 다이얼: 얇은 금 테 + 분 눈금 + 금색 로마 숫자(똑바로, 작게)
    o.append(f'<circle cx="{MX}" cy="{MY}" r="{MR}" fill="none" stroke="#B08433" stroke-width="1"/>')
    for i in range(60):
        f5 = i % 5 == 0
        x1, y1 = pol(i * 6, MR - (9 if f5 else 6), MX, MY); x2, y2 = pol(i * 6, MR - 2, MX, MY)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2c2a26" stroke-width="{1.3 if f5 else .6}"/>')
    roman = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for k, t in enumerate(roman):
        if k == 4:   # 스몰 세컨즈가 덮는 자리(랑에1처럼 숫자를 생략)
            continue
        x, y = pol(k * 30, MR - 28, MX, MY)
        o.append(f'<text x="{x:.1f}" y="{y+7:.1f}" font-family="Noto Serif Display, P052, serif" font-weight="600" font-size="20" fill="url(#gold)" stroke="#7a5a1c" stroke-width=".4" text-anchor="middle" filter="url(#sh)">{t}</text>')
    # 오른쪽 위 빅데이트(두 칸, 금 테)
    d1, d2 = f"{day:02d}"
    bx, by = C + 70, C - 160
    for i, ch in enumerate((d1, d2)):
        x = bx + i * 36
        o.append(f'<rect x="{x-2}" y="{by-2}" width="36" height="48" rx="1.5" fill="url(#gold)" filter="url(#sh)"/>'
                 f'<rect x="{x}" y="{by}" width="32" height="44" fill="#FBFAF6"/>'
                 f'<rect x="{x}" y="{by}" width="32" height="5" fill="#000" opacity=".10"/>'
                 f'<text x="{x+16}" y="{by+35}" font-family="Noto Serif Display, P052, serif" font-weight="600" font-size="36" fill="#1d1c1a" text-anchor="middle">{ch}</text>')
    # 오른쪽 요일 창
    yx, yy = C + 150, C - 34
    dc = "#2A55B8" if wd == 5 else "#B3261E" if wd == 6 else "#1d1c1a"
    o.append(f'<rect x="{yx-2}" y="{yy-2}" width="38" height="40" rx="1.5" fill="url(#gold)" filter="url(#sh)"/>'
             f'<rect x="{yx}" y="{yy}" width="34" height="36" fill="#FBFAF6"/>'
             f'<rect x="{yx}" y="{yy}" width="34" height="5" fill="#000" opacity=".10"/>'
             f'<text x="{yx+17}" y="{yy+27}" font-family="Noto Serif CJK KR" font-weight="600" font-size="24" fill="{dc}" text-anchor="middle">{WD[wd]}</text>')
    # 오른쪽 아래 스몰 세컨즈
    sx, sy, sr = C + 104, C + 112, 46
    o.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#E7E1D2" stroke="#B08433" stroke-width="1"/>')
    for k in range(4, int(sr), 3):
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{k}" fill="none" stroke="#000" stroke-width=".5" opacity=".05"/>')
    for i in range(60):
        f5 = i % 5 == 0
        x1, y1 = pol(i * 6, sr - (7 if f5 else 4), sx, sy); x2, y2 = pol(i * 6, sr - 1.5, sx, sy)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2c2a26" stroke-width="{1.1 if f5 else .5}"/>')
    for t, a in (("60", 0), ("15", 90), ("30", 180), ("45", 270)):
        x, y = pol(a, sr - 17, sx, sy)
        o.append(f'<text x="{x:.1f}" y="{y+3.6:.1f}" font-family="Noto Serif Display, P052, serif" font-size="10" fill="#2c2a26" text-anchor="middle">{t}</text>')
    o.append(f'<g transform="translate({sx} {sy}) rotate({SA})" filter="url(#sh)"><rect x="-.8" y="-{sr-4}" width="1.6" height="{sr+6}" fill="{ORANGE}"/></g>'
             f'<circle cx="{sx}" cy="{sy}" r="2.6" fill="url(#gold)"/>')
    # 메인 바늘(금색 랜싯)
    o.append(faceted(HA, [(0, 18), (3.4, 14), (5.6, -40), (0, -96)], "#F6E2A4", "#B08433", "#6e5220", MX, MY))
    o.append(faceted(MA, [(0, 20), (2.8, 16), (4.4, -60), (0, -138)], "#F6E2A4", "#B08433", "#6e5220", MX, MY))
    o.append(f'<circle cx="{MX}" cy="{MY}" r="5.5" fill="url(#gold)" stroke="#6e5220" stroke-width=".6"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[3:]]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[2], "w").write({"silver": silver, "lange": lange}[sys.argv[1]](dt))
    print("ok", sys.argv[2])
