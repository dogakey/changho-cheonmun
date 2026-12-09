#!/usr/bin/env python3
"""천상(天象) 판 — 한국의 시간 연작의 두 번째 판. 천상열차분야지도 탁본 느낌(먹 바탕, 종이빛 선·별, 색 없음).
내규·적도·외규, 28수 경계(수도 비율), 별자리, 비켜 앉은 황도, 바깥 띠 24절기(춘분·하지·추분·동지 글자, 하지=12시)와 태양 표시,
6시 달 위상. 족자(요일·날짜)·시간대 낙관·비녀 바늘은 창호 판과 같은 문법(바늘은 호분빛).
사용: gen_cheonsang.py <출력.svg> [YYYY MM DD 시 분 초]  (입력=한국 시각)"""
import math, sys, random, datetime
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import glyphs, hands_kr, gen_hanji as hj, gen_orloj63 as astro

C, ORANGE, INK = 227, "#F0501E", "#1f2328"
PAPER = "#DDD5C3"
WD = "월화수목금토일"
SU = [12, 9, 15, 5, 5, 18, 11, 26, 8, 12, 10, 17, 16, 9, 16, 12, 14, 11, 16, 2, 9, 33, 4, 15, 7, 18, 18, 17]   # 28수 수도
pol = hj.pol

DEFS = hj.DEFS.replace('</defs>', '''<radialGradient id="stone" cx="48%" cy="42%" r="70%"><stop offset="0" stop-color="#23262a"/><stop offset=".7" stop-color="#181a1d"/><stop offset="1" stop-color="#101113"/></radialGradient>
<filter id="rub" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 .86  0 0 0 0 .83  0 0 0 0 .76  0 0 0 -2.6 1.25"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<linearGradient id="hobun" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#b9b3a6"/><stop offset="1" stop-color="#ece7dc"/></linearGradient>
</defs>''')


def line_c(r, w=1, op=.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{PAPER}" stroke-width="{w}" opacity="{op}"{d}/>'


def build(dt_kst):
    dt = dt_kst.replace(tzinfo=astro.KST)
    h, m, s = dt_kst.hour, dt_kst.minute, dt_kst.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day = dt_kst.weekday(), dt_kst.day
    lam, ph = astro.sun_longitude(dt), astro.moon_phase(dt)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">', DEFS,
         '<rect width="454" height="454" fill="#000"/>', f'<circle cx="{C}" cy="{C}" r="218" fill="url(#stone)"/>',
         f'<rect width="454" height="454" fill="#000" filter="url(#rub)" clip-path="url(#dial)" opacity=".35"/>']
    # 바깥 띠: 24절기 눈금(하지=12시) + 네 절기 글자
    o += [line_c(214, 1.2, .7), line_c(196, 1, .6)]
    for i in range(24):
        a = (i * 15 - 90) % 360
        big = i % 6 == 0
        x1, y1 = pol(a, 196); x2, y2 = pol(a, 214 if big else 203)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{PAPER}" stroke-width="{1.6 if big else .8}" opacity=".75"/>')
    for name, lam0 in (("춘분", 0), ("하지", 90), ("추분", 180), ("동지", 270)):
        a = (lam0 - 90) % 360
        for j, ch in enumerate(name):
            aa = a + (j - .5) * 7.2 * (1 if not 90 < a < 270 else -1)
            x, y = pol(aa, 205)
            rot = aa + 180 if 90 < a < 270 else aa
            o.append(f'<g transform="rotate({rot:.1f} {x:.1f} {y:.1f})">{glyphs.render(ch, x - 6.5, y - 6.5, 13, PAPER)}</g>')
    sx, sy = pol((lam - 90) % 360, 196)
    o.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="#F3EBD8" stroke="#101113" stroke-width="1"/>')
    # 하늘: 외규·적도·내규, 28수 경계, 비켜 앉은 황도
    o += [line_c(176, 1, .55), line_c(118, .9, .5), line_c(46, .9, .5)]
    o.append(f'<circle cx="{C}" cy="{C-26}" r="118" fill="none" stroke="{PAPER}" stroke-width=".8" opacity=".45" stroke-dasharray="3 3"/>')
    acc, tot = 0, sum(SU)
    for w in SU:
        a = acc / tot * 360 + 8
        x1, y1 = pol(a, 46); x2, y2 = pol(a, 176)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{PAPER}" stroke-width=".6" opacity=".38"/>')
        acc += w
    # 별자리(수마다 몇 개의 별을 잇는다)
    rnd = random.Random(28)
    acc = 0
    for w in SU:
        a0, a1 = acc / tot * 360 + 8, (acc + w) / tot * 360 + 8
        pts = [pol(rnd.uniform(a0 + .5, a1 - .5), rnd.uniform(56, 168)) for _ in range(rnd.randint(2, 5))]
        pts.sort()
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{PAPER}" stroke-width=".5" opacity=".4"/>')
        for x, y in pts:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.choice((1.3, 1.7, 2.2))}" fill="#F1EADB" opacity=".9"/>')
        acc += w
    # 시 눈금(종이빛 막대)
    for k in range(12):
        x1, y1 = pol(k * 30, 180); x2, y2 = pol(k * 30, 193)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#F1EADB" stroke-width="{4 if k == 0 else 2.6}"/>')
    # 6시 달
    o.append(f'<circle cx="{C}" cy="{C+128}" r="15" fill="#101113" stroke="{PAPER}" stroke-width=".8" opacity=".9"/>' + astro.moon(C, C + 128, 11, ph).replace(astro.IVORY, "#F1EADB"))
    # 족자(창호와 같음)
    cx, top, bot, w = C + 78, C - 66, C + 42, 36
    hw, d = w / 2, f"{day:02d}"
    o.append(f'<g filter="url(#shh)"><rect x="{cx-hw}" y="{top}" width="{w}" height="{bot-top}" fill="#CBC2AF"/></g>'
             f'<rect x="{cx-hw-1}" y="{top-4}" width="{w+2}" height="5" rx="1.5" fill="#0c0d0f"/>'
             f'<rect x="{cx-hw+4.5}" y="{top+6}" width="{w-9}" height="{bot-top-12}" fill="#F6F1E4" stroke="#8f7d5e" stroke-width=".6"/>'
             f'<rect x="{cx-hw-4}" y="{bot}" width="{w+8}" height="6" rx="3" fill="#0c0d0f"/>'
             f'<rect x="{cx-hw-8}" y="{bot-.5}" width="5" height="7" rx="1.5" fill="#0c0d0f"/><rect x="{cx+hw+3}" y="{bot-.5}" width="5" height="7" rx="1.5" fill="#0c0d0f"/>'
             + glyphs.render(WD[wd], cx - 10.5, top + 11, 21, INK)
             + f'<line x1="{cx-7}" y1="{top+38}" x2="{cx+7}" y2="{top+38}" stroke="#8f7d5e" stroke-width=".6"/>'
             + glyphs.render_digits(d[0], cx, top + 44, 24, INK) + glyphs.render_digits(d[1], cx, top + 72, 24, INK))
    # 시간대 낙관(창호와 같음)
    word = hj.time_word(dt_kst)
    cs, gap, pad = 20, 2.5, 5
    sh, sw = pad * 2 + cs * len(word) + gap * (len(word) - 1), cs + pad * 2
    nx, ny = C - 67, C + 50
    seal = (f'<rect x="{nx-sw/2}" y="{ny-sh/2}" width="{sw}" height="{sh}" rx="3" fill="{ORANGE}"/>'
            f'<rect x="{nx-sw/2+2.6}" y="{ny-sh/2+2.6}" width="{sw-5.2}" height="{sh-5.2}" rx="1.6" fill="none" stroke="#FBF3EA" stroke-width="1"/>')
    for j, ch in enumerate(word):
        seal += glyphs.render(ch, nx - cs / 2, ny - sh / 2 + pad + j * (cs + gap), cs, "#FBF3EA")
    o.append(f'<g transform="rotate(-2 {nx} {ny})" filter="url(#stamp)" opacity=".86">{seal}</g>')
    # 비녀 바늘(호분빛) + 주홍 초침
    kw = dict(light="#F4EFE4", dark="#BDB6A8", edge="#0c0d0f")
    o.append(hands_kr.hand2(HA, C, C, length=114, bud_w=8.8, shaft_w=4.3, shaft_ratio=.58, tail=12, bead_r=3.4, **kw))
    o.append(hands_kr.hand2(MA, C, C, length=180, bud_w=5.8, shaft_w=3.1, shaft_ratio=.64, tail=14, bead_r=0, **kw))
    o.append(f'<g transform="translate({C} {C}) rotate({SA})"><rect x="-.8" y="-183" width="1.6" height="207" fill="{ORANGE}"/><circle cx="0" cy="24" r="3" fill="{ORANGE}"/></g>'
             f'<circle cx="{C}" cy="{C}" r="6" fill="url(#hobun)" stroke="#0c0d0f" stroke-width=".6"/><circle cx="{C}" cy="{C}" r="2" fill="{ORANGE}"/>')
    o.append(f'<circle cx="{C}" cy="{C}" r="216.5" fill="none" stroke="#0a0b0c" stroke-width="3.2"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[2:]]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt))
    print("ok", sys.argv[1])
