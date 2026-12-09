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
    # 요일·날짜 기둥: 중심과 3시 인덱스 사이. 주련처럼 나무판에 호분(흰) 글자를 새기고, 갓·받침에 단청 색띠
    px, py, pw, ph = C + 72, C - 62, 38, 124
    HOBUN = "#F3EBD8"
    dc = "#86AEEB" if wd == 5 else "#E8584A" if wd == 6 else HOBUN
    d = f"{day:02d}"
    def dancheong(y, flip=False):
        bands = [("#2F7D6D", 3.2), ("#F3EBD8", 1), ("#C8433A", 2.4), ("#E9C25A", 1)]
        if flip:
            bands = bands[::-1]
        out, yy = [], y
        for col, hgt in bands:
            out.append(f'<rect x="{px-6}" y="{yy:.1f}" width="{pw+12}" height="{hgt}" fill="{col}"/>')
            yy += hgt
        return "".join(out)
    grain = "".join(f'<path d="M{px+gx:.1f} {py} q {2.2 if i%2 else -2.2} {ph/3:.1f} 0 {ph/1.5:.1f} t 0 {ph/3:.1f}" fill="none" stroke="#c9a77c" stroke-width=".6" opacity=".22"/>'
                    for i, gx in enumerate((3, 8, 14, 22, 29, 35)))
    o.append(f'<g filter="url(#shh)"><rect x="{px-3}" y="{py-3}" width="{pw+6}" height="{ph+6}" rx="1.5" fill="url(#wood)"/>'
             f'<rect x="{px-6}" y="{py-11}" width="{pw+12}" height="9" rx="1" fill="url(#wood)"/>'
             f'<rect x="{px-6}" y="{py+ph+2}" width="{pw+12}" height="9" rx="1" fill="url(#wood)"/></g>'
             + dancheong(py - 10) + dancheong(py + ph + 2.4, True)
             + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#4a3324"/>' + grain
             + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="#2a1c12" stroke-width="1"/>'
             f'<line x1="{px+9}" y1="{py+41}" x2="{px+pw-9}" y2="{py+41}" stroke="{HOBUN}" stroke-width=".7" opacity=".55"/>'
             # 새긴 글자: 어두운 그림자를 살짝 아래에 깔고 호분을 올린다
             + glyphs.render(WD[wd], px + 5, py + 9, 28, "#1c120b") + glyphs.render(WD[wd], px + 5, py + 8, 28, dc)
             + glyphs.render_digits(d[0], px + pw / 2, py + 50, 32, "#1c120b") + glyphs.render_digits(d[0], px + pw / 2, py + 49, 32, HOBUN)
             + glyphs.render_digits(d[1], px + pw / 2, py + 87, 32, "#1c120b") + glyphs.render_digits(d[1], px + pw / 2, py + 86, 32, HOBUN))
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
