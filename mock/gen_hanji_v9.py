#!/usr/bin/env python3
"""낮 판 v9 '창호(窓戶)' — 한국의 시간 연작. 남의 시계 문법이 아니라 우리 재료로 만든 문법.
- 다이얼: 한지(섬유결이 보이는 따뜻한 흰색).
- 바깥 띠: 아(亞)자 창살 무늬를 얕게 새긴 띠, 안쪽 가장자리에 먹색 분 눈금.
- 인덱스: 짧은 강철 막대, 12시는 이중.
- 바늘: 버들잎 모양, 먹색 몸체에 강철 테(흰 한지 위에서 가장 잘 읽힘).
- 초침: 주홍(베젤 주황 = 단청의 주홍), 꼬리에 작은 원.
- 6시: 주홍 낙관(도장) — 이 시계의 표식. 3시: 요일·날짜 창(명조).
사용: gen_hanji.py <출력.svg> [YYYY MM DD 시 분 초]"""
import math, sys, datetime

C = 227
ORANGE = "#F0501E"
INK = "#1f2328"
WD = "월화수목금토일"


def pol(a, r, cx=C, cy=C):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


DEFS = '''<defs>
<radialGradient id="hanji" cx="46%" cy="40%" r="72%"><stop offset="0" stop-color="#F5F1E6"/><stop offset=".7" stop-color="#EBE4D3"/><stop offset="1" stop-color="#DCD3BE"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9aa0a8"/><stop offset="1" stop-color="#e9ebee"/></linearGradient>
<filter id="fiber" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="3" seed="11"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".22"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="fiber2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".2 .015" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".12"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.4" dy="2" stdDeviation="1.1" flood-color="#3a2f1c" flood-opacity=".30"/></filter>
<filter id="shh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2.4" dy="3.2" stdDeviation="1.7" flood-color="#3a2f1c" flood-opacity=".32"/></filter>
<pattern id="aja" width="16" height="16" patternUnits="userSpaceOnUse">
  <path d="M2 2 H14 V6 H10 V10 H14 V14 H2 V10 H6 V6 H2 Z" fill="none" stroke="#5a4a32" stroke-width="1"/>
</pattern>
<clipPath id="dial"><circle cx="227" cy="227" r="218"/></clipPath>
<clipPath id="band"><path d="M 227 9 A 218 218 0 1 1 226.9 9 Z M 227 41 A 186 186 0 1 0 227.1 41 Z" clip-rule="evenodd"/></clipPath>
</defs>'''


def willow(angle, tip, w, tail):
    """버들잎 바늘: 먹색 두 면 + 강철 테."""
    half = [(0, tail), (w * .35, tail - 4), (w, -tip * .30), (w * .55, -tip * .70), (0, -tip)]
    l = " ".join(f"{-x:.1f},{y:.1f}" for x, y in half)
    r = " ".join(f"{x:.1f},{y:.1f}" for x, y in half)
    return (f'<g transform="translate({C} {C}) rotate({angle})" filter="url(#shh)">'
            f'<polygon points="{l}" fill="#3a4049" stroke="url(#steel)" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<polygon points="{r}" fill="{INK}" stroke="url(#steel)" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<line x1="0" y1="{tail-4}" x2="0" y2="{-tip+6}" stroke="#c9ced6" stroke-width=".6" opacity=".7"/></g>')


def build(dt):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day = dt.weekday(), dt.day
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">', DEFS,
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#0a0a0b"/>',
         f'<circle cx="{C}" cy="{C}" r="218" fill="url(#hanji)"/>',
         f'<rect width="454" height="454" fill="#7a6a50" filter="url(#fiber)" clip-path="url(#dial)"/>',
         f'<rect width="454" height="454" fill="#7a6a50" filter="url(#fiber2)" clip-path="url(#dial)"/>',
         # 아자 창살 띠(얕게 새김)
         f'<rect width="454" height="454" fill="url(#aja)" clip-path="url(#band)" opacity=".22"/>',
         f'<circle cx="{C}" cy="{C}" r="186" fill="none" stroke="#8a7a5c" stroke-width=".9"/>',
         f'<circle cx="{C}" cy="{C}" r="214" fill="none" stroke="#8a7a5c" stroke-width=".7" opacity=".7"/>']
    # 먹색 분 눈금(띠 안쪽 가장자리)
    for i in range(60):
        f5 = i % 5 == 0
        x1, y1 = pol(i * 6, 178 if f5 else 181); x2, y2 = pol(i * 6, 186)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{1.6 if f5 else .7}"/>')
    # 강철 막대 인덱스
    def bar(a, dx=0, w=7):
        return (f'<g transform="translate({C+dx} {C}) rotate({a})" filter="url(#sh)">'
                f'<rect x="{-w/2}" y="-172" width="{w/2}" height="28" fill="#FDFDFD" stroke="#6d7178" stroke-width=".5"/>'
                f'<rect x="0" y="-172" width="{w/2}" height="28" fill="#A9AEB5" stroke="#6d7178" stroke-width=".5"/></g>')
    for k in (1, 2, 4, 5, 6, 7, 8, 9, 10, 11):
        o.append(bar(k * 30))
    o.append(bar(0, -6, 6)); o.append(bar(0, 6, 6))
    # 3시 요일·날짜 창
    wx, wy, ww, wh = C + 98, C - 19, 70, 38
    dc = "#2A55B8" if wd == 5 else "#B3261E" if wd == 6 else INK
    o.append(f'<rect x="{wx-2}" y="{wy-2}" width="{ww+4}" height="{wh+4}" rx="1.5" fill="url(#steel)" filter="url(#sh)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#FBF8F0"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="4" fill="#000" opacity=".08"/>'
             f'<line x1="{wx+29}" y1="{wy+6}" x2="{wx+29}" y2="{wy+wh-6}" stroke="#b9b2a2" stroke-width=".8"/>'
             f'<text x="{wx+14.5}" y="{wy+wh/2+8}" font-family="Noto Serif CJK KR" font-weight="600" font-size="21" fill="{dc}" text-anchor="middle">{WD[wd]}</text>'
             f'<text x="{wx+29+20.5}" y="{wy+wh/2+8.5}" font-family="Noto Serif Display, P052, serif" font-weight="600" font-size="25" fill="{INK}" text-anchor="middle">{day}</text>')
    # 6시 주홍 낙관
    nx, ny, ns = C, C + 104, 26
    o.append(f'<g transform="rotate(-3 {nx} {ny})"><rect x="{nx-ns/2}" y="{ny-ns/2}" width="{ns}" height="{ns}" rx="2.5" fill="{ORANGE}" opacity=".92"/>'
             f'<rect x="{nx-ns/2+2.2}" y="{ny-ns/2+2.2}" width="{ns-4.4}" height="{ns-4.4}" rx="1.5" fill="none" stroke="#FBF3EA" stroke-width="1"/>'
             f'<text x="{nx}" y="{ny+7}" font-family="Noto Serif CJK KR" font-weight="900" font-size="19" fill="#FBF3EA" text-anchor="middle">時</text></g>')
    # 바늘
    o.append(willow(HA, 132, 7.5, 20))
    o.append(willow(MA, 182, 5.6, 22))
    o.append(f'<g transform="translate({C} {C}) rotate({SA})" filter="url(#sh)"><rect x="-.8" y="-190" width="1.6" height="224" fill="{ORANGE}"/>'
             f'<circle cx="0" cy="28" r="4.6" fill="none" stroke="{ORANGE}" stroke-width="1.8"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="6" fill="url(#steel)" stroke="#5e636b" stroke-width=".6"/><circle cx="{C}" cy="{C}" r="2" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[2:]]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt))
    print("ok", sys.argv[1])
