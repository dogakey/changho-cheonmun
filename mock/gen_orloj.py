#!/usr/bin/env python3
"""시안 v6 '천문 시계탑' — 프라하(황금 링·황도 12궁·태양/달)·산마르코(짙은 청색+금별)·빅벤/그랜드센트럴(오팔 유리 숫자 띠·황동)·
치트글로게(위 큰 시계판+아래 천문 보조판)·메카(멀리서도 읽히는 대비)를 합친 안. 사용: gen_orloj.py <출력.svg> [YYYY MM DD 시 분 초]"""
import math, sys, random, datetime

C = 227
ORANGE = "#F0501E"
GOLD, GOLD_D = "#D9B35B", "#3a2a08"
NAVY = "#0a1233"
IVORY = "#F1E6B8"
ZOD = "♈♉♊♋♌♍♎♏♐♑♒♓"
ROMAN = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
WD = "월화수목금토일"
# 태양황경 0도(춘분)부터 15도마다
JEOLGI = ["춘분", "청명", "곡우", "입하", "소만", "망종", "하지", "소서", "대서", "입추", "처서", "백로",
          "추분", "한로", "상강", "입동", "소설", "대설", "동지", "소한", "대한", "입춘", "우수", "경칩"]


def pol(a, r):
    t = math.radians(a)
    return C + r * math.sin(t), C - r * math.cos(t)


def moon_phase(dt):
    jd = dt.toordinal() + 1721424.5 + (dt.hour + dt.minute / 60) / 24
    return ((jd - 2451550.26) / 29.530588853) % 1.0


def sun_longitude(dt):
    n = dt.timetuple().tm_yday + dt.hour / 24 - 1
    M = math.radians(357.5291 + 0.98560028 * (n - 0.0))  # 평균근점이각 (J2000 기준 대략)
    # 간이식: 춘분(약 3/20.5) 기준 + 타원 보정
    lam = (n - 79.5) * 0.985647 + 1.915 * math.sin(math.radians((n - 3.5) * 0.985647)) * 0
    lam += 1.915 * math.sin(math.radians((n - 2.5) * 0.985647)) - 1.915 * math.sin(math.radians((79.5 - 2.5) * 0.985647))
    return lam % 360


def star(x, y, r, col=GOLD, op=1):
    k = r * .28
    pts = [(0, -r), (k, -k), (r, 0), (k, k), (0, r), (-k, k), (-r, 0), (-k, -k)]
    return (f'<polygon points="{" ".join(f"{x+px:.1f},{y+py:.1f}" for px, py in pts)}" fill="{col}" opacity="{op}"/>')


def moon(cx, cy, R, p):
    q = p if p < .5 else 1 - p
    rx = R * abs(math.cos(2 * math.pi * q))
    sweep = 0 if q < .25 else 1
    lit = (f'M {cx} {cy-R} A {R} {R} 0 0 1 {cx} {cy+R} A {rx:.2f} {R} 0 0 {sweep} {cx} {cy-R} Z')
    flip = f' transform="translate({2*cx} 0) scale(-1 1)"' if p >= .5 else ''
    return (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#1b2a55"/>'
            f'<path d="{lit}" fill="{IVORY}"{flip}/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#6b7bb0" stroke-width=".8"/>')


def gold_hand(angle, parts):
    """어두운 외곽선 층을 먼저 깔고 금색 층을 올린다. GOLDFILL=색, STK=다각형 외곽선, SW5=굵은 선 폭."""
    dark = "".join(p.replace("GOLDFILL", "#1a1204").replace("STK", 'stroke="#1a1204" stroke-width="5"').replace("SW5", 'stroke-width="10"') for p in parts)
    gold = "".join(p.replace("GOLDFILL", "url(#gold)").replace("STK", 'stroke="none"').replace("SW5", 'stroke-width="5.4"') for p in parts)
    return f'<g transform="translate({C} {C}) rotate({angle})">{dark}{gold}</g>'


def build(dt, band="zodiac"):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, date = dt.weekday(), dt.day
    lam = sun_longitude(dt)
    p = moon_phase(dt)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">',
         '''<defs>
<radialGradient id="sky" cx="50%" cy="45%" r="62%"><stop offset="0" stop-color="#1c3f94"/><stop offset=".6" stop-color="#0f2362"/><stop offset="1" stop-color="#070f33"/></radialGradient>
<radialGradient id="opal" cx="50%" cy="50%" r="50%"><stop offset=".7" stop-color="#E6DFC6"/><stop offset="1" stop-color="#CFC6A6"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6E3A0"/><stop offset=".5" stop-color="#B98A2C"/><stop offset="1" stop-color="#EBCB73"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f4f4"/><stop offset=".5" stop-color="#8a8a8a"/><stop offset="1" stop-color="#d8d8d8"/></linearGradient>
</defs>''',
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#05070f"/>',
         # 황금 외곽 링 + 분 눈금
         f'<circle cx="{C}" cy="{C}" r="219" fill="url(#gold)"/>',
         f'<circle cx="{C}" cy="{C}" r="203" fill="{NAVY}"/>']
    for i in range(60):
        x1, y1 = pol(i * 6, 205); x2, y2 = pol(i * 6, 217 if i % 5 == 0 else 214)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2b1f06" stroke-width="{2.4 if i%5==0 else 1}"/>')
    # 황도 띠: 12궁 기호 또는 24절기 한글
    cur = int(lam // 15)
    if band == "jeolgi":
        for i in range(24):
            x1, y1 = pol(i * 15 + 7.5, 172); x2, y2 = pol(i * 15 + 7.5, 203)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-width="{1 if i%2 else 1.4}" opacity="{.45 if i%2 else .8}"/>')
            a = i * 15
            x, y = pol(a, 188)
            rot = a + 180 if 90 < a < 270 else a
            now = i == cur
            o.append(f'<text transform="rotate({rot} {x:.1f} {y:.1f})" x="{x:.1f}" y="{y+4.6:.1f}" font-family="Noto Sans CJK KR, sans-serif" '
                     f'font-size="{13 if now else 12}" font-weight="bold" fill="{"#FFF3C9" if now else GOLD}" opacity="{1 if now else .8}" text-anchor="middle">{JEOLGI[i]}</text>')
    else:
        for i in range(12):
            x1, y1 = pol(i * 30, 172); x2, y2 = pol(i * 30, 203)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-width="1" opacity=".7"/>')
            x, y = pol(i * 30 + 15, 188)
            o.append(f'<text x="{x:.1f}" y="{y+7:.1f}" font-family="DejaVu Sans, Noto Sans Symbols, sans-serif" font-size="20" fill="{GOLD}" text-anchor="middle">{ZOD[i]}&#xFE0E;</text>')
    # 오팔 유리 숫자 띠
    o.append(f'<circle cx="{C}" cy="{C}" r="172" fill="url(#opal)"/>')
    o.append(f'<circle cx="{C}" cy="{C}" r="130" fill="url(#sky)"/>')
    for r in (203, 172, 130):
        o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="url(#gold)" stroke-width="{2 if r==130 else 1.6}"/>')
    for k, t in enumerate(ROMAN):
        a = k * 30
        x, y = pol(a, 151)
        rot = a + 180 if 90 < a < 270 else a
        o.append(f'<text transform="rotate({rot} {x:.1f} {y:.1f})" x="{x:.1f}" y="{y+8.5:.1f}" font-family="DejaVu Serif, serif" '
                 f'font-size="25" font-weight="bold" fill="#101a45" text-anchor="middle">{t}</text>')
    # 안쪽 하늘: 햇살 무늬 + 금별
    for i in range(36):
        x1, y1 = pol(i * 10, 24); x2, y2 = pol(i * 10, 128)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-width=".6" opacity=".10"/>')
    rnd = random.Random(7)
    placed = 0
    while placed < 22:
        a, r = rnd.uniform(0, 360), rnd.uniform(34, 120)
        x, y = pol(a, r)
        if (x > C + 38 and abs(y - C) < 36) or (abs(x - C) < 42 and y > C + 34):  # 날짜 창·달 자리 비움
            continue
        o.append(star(x, y, rnd.choice((2.5, 3, 4, 5, 6)), GOLD, rnd.choice((.8, .9, 1))))
        placed += 1
    # 6시 달 위상 보조판(치트글로게의 아래쪽 천문판)
    mx, my = C, C + 82
    o.append(f'<circle cx="{mx}" cy="{my}" r="35" fill="url(#gold)"/><circle cx="{mx}" cy="{my}" r="32" fill="#060d26"/>')
    o.append(star(mx - 22, my - 16, 2.4)); o.append(star(mx + 23, my - 10, 2)); o.append(star(mx + 14, my + 22, 2.2)); o.append(star(mx - 20, my + 18, 1.8))
    o.append(moon(mx, my, 17, p))
    # 3시 요일·날짜 창
    wx, wy, ww, wh = C + 32, C - 24, 82, 48
    dc = "#6F95FF" if wd == 5 else "#FF6A5C" if wd == 6 else IVORY
    o.append(f'<rect x="{wx-3.5}" y="{wy-3.5}" width="{ww+7}" height="{wh+7}" rx="3" fill="url(#gold)"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="1.5" fill="#070b1c"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="7" fill="#000" opacity=".5"/>'
             f'<line x1="{wx+34}" y1="{wy}" x2="{wx+34}" y2="{wy+wh}" stroke="#3a4468" stroke-width="1.2"/>'
             f'<text x="{wx+17}" y="{wy+wh/2+10}" font-family="Noto Sans CJK KR, sans-serif" font-size="28" font-weight="bold" fill="{dc}" text-anchor="middle">{WD[wd]}</text>'
             f'<text x="{wx+34+25}" y="{wy+wh/2+10.5}" font-family="DejaVu Sans, sans-serif" font-size="30" font-weight="bold" fill="{IVORY}" text-anchor="middle">{date}</text>')
    # 황도 위 태양 표시(실제 황경)
    sx, sy = pol(lam, 188 if band != "jeolgi" else 173)
    o.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{10 if band != "jeolgi" else 6.5}" fill="url(#gold)" stroke="#2b1f06" stroke-width="1.2"/>'
             f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{4 if band != "jeolgi" else 2.8}" fill="{ORANGE}"/>')
    # 12시 주황 보석
    jx, jy = pol(0, 211)
    o.append(f'<circle cx="{jx:.1f}" cy="{jy:.1f}" r="8.5" fill="url(#gold)" stroke="#2b1f06" stroke-width="1"/>'
             f'<circle cx="{jx:.1f}" cy="{jy:.1f}" r="5.6" fill="{ORANGE}"/><circle cx="{jx-1.5:.1f}" cy="{jy-1.8:.1f}" r="1.6" fill="#ffd3b8" opacity=".8"/>')
    # 시침(구멍 뚫린 창끝형)과 분침(마름모 장식 검형)
    hour = ['<line x1="0" y1="24" x2="0" y2="-12" stroke="GOLDFILL" SW5 stroke-linecap="round"/>',
            '<polygon points="-3,-10 3,-10 2.2,-66 -2.2,-66" fill="GOLDFILL" STK stroke-linejoin="round"/>',
            '<circle cx="0" cy="-76" r="9.5" fill="none" stroke="GOLDFILL" SW5/>',
            '<polygon points="-5.2,-88 0,-138 5.2,-88 0,-82" fill="GOLDFILL" STK stroke-linejoin="round"/>']
    mini = ['<polygon points="-3.2,30 3.2,30 1.4,-150 0,-194 -1.4,-150" fill="GOLDFILL" STK stroke-linejoin="round"/>',
            '<polygon points="0,-132 6.5,-148 0,-164 -6.5,-148" fill="GOLDFILL" STK stroke-linejoin="round"/>',
            '<circle cx="0" cy="22" r="5.5" fill="GOLDFILL" STK/>']
    o.append(gold_hand(HA, hour))
    o.append(gold_hand(MA, mini))
    # 초침(주황)
    o.append(f'<g transform="translate({C} {C}) rotate({SA})"><rect x="-1.3" y="-198" width="2.6" height="250" fill="{ORANGE}"/>'
             f'<rect x="-3" y="18" width="6" height="34" fill="{ORANGE}"/><circle cx="0" cy="-130" r="5" fill="{ORANGE}"/><circle cx="0" cy="-130" r="2.2" fill="{IVORY}"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="9" fill="url(#gold)" stroke="#2b1f06" stroke-width="1"/><circle cx="{C}" cy="{C}" r="3.8" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    band = "jeolgi" if "--jeolgi" in sys.argv else "zodiac"
    a = [int(x) for x in sys.argv[2:] if not x.startswith("--")]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt, band))
    print("ok", sys.argv[1], "달 위상", round(moon_phase(dt), 3), "태양 황경", round(sun_longitude(dt), 1))
