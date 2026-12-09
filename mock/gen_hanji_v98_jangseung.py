#!/usr/bin/env python3
"""낮 판 v9 '창호(窓戶)' — 한국의 시간 연작. 남의 시계 문법이 아니라 우리 재료로 만든 문법.
- 다이얼: 한지(섬유결이 보이는 따뜻한 흰색).
- 바깥 띠: 아(亞)자 창살 무늬를 얕게 새긴 띠, 안쪽 가장자리에 먹색 분 눈금.
- 인덱스: 짧은 강철 막대, 12시는 이중.
- 바늘: 버들잎 모양, 먹색 몸체에 강철 테(흰 한지 위에서 가장 잘 읽힘).
- 초침: 주홍(베젤 주황 = 단청의 주홍), 꼬리에 작은 원.
- 6시: 주홍 낙관(도장) — 이 시계의 표식. 3시: 요일·날짜 창(명조).
사용: gen_hanji.py <출력.svg> [YYYY MM DD 시 분 초]"""
import math, sys, datetime, random
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import glyphs
import hands_kr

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
<filter id="fiber" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="3" seed="11"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".30"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="fiber2" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".2 .015" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".16"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.4" dy="2" stdDeviation="1.1" flood-color="#3a2f1c" flood-opacity=".30"/></filter>
<filter id="shh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2.4" dy="3.2" stdDeviation="1.7" flood-color="#3a2f1c" flood-opacity=".32"/></filter>
<filter id="cloud" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="3" seed="21"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".30"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="stamp" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="8" result="m"/><feColorMatrix in="m" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.0" result="mask"/><feComposite in="d" in2="mask" operator="in"/></filter>
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b281c"/><stop offset=".45" stop-color="#6a4a32"/><stop offset="1" stop-color="#36251a"/></linearGradient>
<pattern id="aja" width="16" height="16" patternUnits="userSpaceOnUse">
  <path d="M2 2 H14 V6 H10 V10 H14 V14 H2 V10 H6 V6 H2 Z" fill="none" stroke="#5a4a32" stroke-width="1"/>
</pattern>
<clipPath id="dial"><circle cx="227" cy="227" r="218"/></clipPath>
<clipPath id="band"><path d="M 227 9 A 218 218 0 1 1 226.9 9 Z M 227 41 A 186 186 0 1 0 227.1 41 Z" clip-rule="evenodd"/></clipPath>
</defs>'''


def fibers(n=340, seed=17):
    """닥나무 섬유 가닥: 짧고 굽은 실선을 밝은/어두운 두 톤으로 흩뿌린다."""
    rnd = random.Random(seed)
    o = ['<g clip-path="url(#dial)">']
    for _ in range(n):
        a, r = rnd.uniform(0, 360), 218 * math.sqrt(rnd.random())
        x, y = pol(a, r)
        L, th = rnd.uniform(6, 26), rnd.uniform(0, math.pi)
        bend = rnd.uniform(-5, 5)
        x2, y2 = x + L * math.cos(th), y + L * math.sin(th)
        mx, my = (x + x2) / 2 - bend * math.sin(th), (y + y2) / 2 + bend * math.cos(th)
        light = rnd.random() < .55
        o.append(f'<path d="M{x:.1f} {y:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" '
                 f'stroke="{"#FFFDF6" if light else "#9c8a66"}" stroke-width="{rnd.uniform(.4, 1.1):.2f}" opacity="{rnd.uniform(.35, .75) if light else rnd.uniform(.18, .38):.2f}"/>')
    o.append('</g>')
    return "\n".join(o)


def willow(angle, tip, w, tail):
    """버들잎 바늘: 먹색 두 면 + 강철 테."""
    half = [(0, tail), (w * .35, tail - 4), (w, -tip * .30), (w * .55, -tip * .70), (0, -tip)]
    l = " ".join(f"{-x:.1f},{y:.1f}" for x, y in half)
    r = " ".join(f"{x:.1f},{y:.1f}" for x, y in half)
    return (f'<g transform="translate({C} {C}) rotate({angle})" filter="url(#shh)">'
            f'<polygon points="{l}" fill="#3a4049" stroke="url(#steel)" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<polygon points="{r}" fill="{INK}" stroke="url(#steel)" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<line x1="0" y1="{tail-4}" x2="0" y2="{-tip+6}" stroke="#c9ced6" stroke-width=".6" opacity=".7"/></g>')


def jangseung(cx, top, bottom, w, hat, inscription):
    """장승: 둥근 머리(눈·코·입을 얕게 새김), 천하대장군은 관을 씀, 나무 몸통, 받침돌. 몸통에 글자를 새긴다."""
    hw, head = w / 2, 30
    o = ['<g filter="url(#shh)">']
    if hat:   # 위가 좁은 관(사모 느낌), 띠 하나
        o.append(f'<polygon points="{cx-hw+3},{top+3} {cx+hw-3},{top+3} {cx+hw-6},{top-15} {cx-hw+6},{top-15}" fill="#2a1c12"/>'
                 f'<rect x="{cx-hw+2}" y="{top-2}" width="{w-4}" height="3" fill="#5a4030"/>')
    o.append(f'<path d="M{cx-hw} {top+head} V{top+12} Q{cx-hw} {top} {cx} {top} Q{cx+hw} {top} {cx+hw} {top+12} V{top+head} Z" fill="url(#wood)"/>'
             f'<rect x="{cx-hw+1.5}" y="{top+head}" width="{w-3}" height="{bottom-top-head}" fill="url(#wood)"/>'
             f'<rect x="{cx-hw-3}" y="{bottom}" width="{w+6}" height="7" rx="3" fill="#8f8a80"/></g>')
    # 얼굴: 부릅뜬 눈, 큰 코, 이를 드러낸 입
    ey = top + 11
    o.append(f'<path d="M{cx-9} {ey-5} q 4 -3 7 0 M{cx+2} {ey-5} q 4 -3 7 0" fill="none" stroke="#1c120b" stroke-width="1.2"/>'
             f'<circle cx="{cx-5.5}" cy="{ey}" r="2.5" fill="#D9CDB4"/><circle cx="{cx+5.5}" cy="{ey}" r="2.5" fill="#D9CDB4"/>'
             f'<circle cx="{cx-5.5}" cy="{ey}" r="1.3" fill="#1c120b"/><circle cx="{cx+5.5}" cy="{ey}" r="1.3" fill="#1c120b"/>'
             f'<path d="M{cx} {ey+2} l -2.5 6 h 5 z" fill="#2a1c12"/>'
             f'<rect x="{cx-5.5}" y="{ey+11}" width="11" height="3.5" rx="1" fill="#C9BBA0" opacity=".85"/>'
             f'<path d="M{cx-3} {ey+11} v4 M{cx} {ey+11} v4 M{cx+3} {ey+11} v4" stroke="#1c120b" stroke-width=".7"/>'
             f'<line x1="{cx-hw+4}" y1="{top+head+2}" x2="{cx+hw-4}" y2="{top+head+2}" stroke="#1c120b" stroke-width=".8" opacity=".6"/>')
    for i, gx in enumerate((-8, -2, 5, 10)):
        o.append(f'<path d="M{cx+gx} {top+head+4} q {1.5 if i%2 else -1.5} {(bottom-top-head)/2:.1f} 0 {bottom-top-head-6:.1f}" fill="none" stroke="#c9a77c" stroke-width=".5" opacity=".25"/>')
    o.append(inscription)
    return "".join(o)


SUNRISE, SUNSET = (7, 28), (17, 15)   # 시안용 서울 11-28 근사값. 기기에서는 매일 계산한 일출·일몰을 쓴다.


def time_word(dt):
    """우리 생활 감각에 맞춤: 자정 넘으면 새벽. 새벽녘(0시~일출+30분) 아침(~11시) 한낮(~일몰-90분)
    해거름(일몰-90~+30분) 저녁(~22시) 한밤(22시~자정)."""
    t = dt.hour * 60 + dt.minute
    sr, ss = SUNRISE[0] * 60 + SUNRISE[1], SUNSET[0] * 60 + SUNSET[1]
    if t < sr + 30: return "새벽녘"
    if t < 11 * 60: return "아침"
    if t < ss - 90: return "한낮"
    if t < ss + 30: return "해거름"
    if t < 22 * 60: return "저녁"
    return "한밤"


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
         f'<rect width="454" height="454" fill="#8a7754" filter="url(#cloud)" clip-path="url(#dial)"/>',
         fibers(),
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
    for k in range(1, 12):
        o.append(bar(k * 30))
    o.append(bar(0, -6, 6)); o.append(bar(0, 6, 6))
    # 3시 요일·날짜 창
    # 요일·날짜 장승 한 쌍(왼쪽 천하대장군=요일, 오른쪽 지하여장군=날짜): 나무 몸에 호분 글자를 새김
    HOBUN = "#F3EBD8"
    dc = "#86AEEB" if wd == 5 else "#E8584A" if wd == 6 else HOBUN
    d = f"{day:02d}"
    o.append(jangseung(C + 66, C - 70, C + 66, 27, True, glyphs.render(WD[wd], C + 66 - 11, C - 6, 22, "#1c120b") + glyphs.render(WD[wd], C + 66 - 11, C - 7, 22, dc)))
    o.append(jangseung(C + 99, C - 60, C + 66, 27, False,
                       glyphs.render_digits(d[0], C + 99, C - 13, 27, "#1c120b") + glyphs.render_digits(d[0], C + 99, C - 14, 27, HOBUN)
                       + glyphs.render_digits(d[1], C + 99, C + 20, 27, "#1c120b") + glyphs.render_digits(d[1], C + 99, C + 19, 27, HOBUN)))
    # 6시 주홍 낙관: 시간대 낱말(직접 만든 판본체), 세로로 쌓은 도장
    word = time_word(dt)
    cs, gap, pad = 22, 2.5, 5
    sh = pad * 2 + cs * len(word) + gap * (len(word) - 1)
    sw = cs + pad * 2
    nx, ny = C, C + 96
    seal = (f'<rect x="{nx-sw/2}" y="{ny-sh/2}" width="{sw}" height="{sh}" rx="3" fill="{ORANGE}"/>'
            f'<rect x="{nx-sw/2+2.6}" y="{ny-sh/2+2.6}" width="{sw-5.2}" height="{sh-5.2}" rx="1.6" fill="none" stroke="#FBF3EA" stroke-width="1"/>')
    for j, ch in enumerate(word):
        seal += glyphs.render(ch, nx - cs / 2, ny - sh / 2 + pad + j * (cs + gap), cs, "#FBF3EA")
    o.append(f'<g transform="rotate(-2 {nx} {ny})" filter="url(#stamp)" opacity=".93">{seal}</g>')
    # 바늘
    o.append(hands_kr.hand("binyeo", HA, C, C, 128, 9.5))
    o.append(hands_kr.hand("binyeo", MA, C, C, 184, 7.4))
    o.append(f'<g transform="translate({C} {C}) rotate({SA})" filter="url(#sh)"><rect x="-.8" y="-190" width="1.6" height="224" fill="{ORANGE}"/>'
             f'<circle cx="0" cy="30" r="4.2" fill="{ORANGE}"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="6" fill="url(#steel)" stroke="#5e636b" stroke-width=".6"/><circle cx="{C}" cy="{C}" r="2" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[2:]]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt))
    print("ok", sys.argv[1])
