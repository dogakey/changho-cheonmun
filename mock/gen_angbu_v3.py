#!/usr/bin/env python3
"""연작 세 번째 판 '앙부일구' — 위에서 내려다본 오목한 청동 해시계.
- 그릇 안: 은입사 절기선(동지~하지 13줄, 영침 끝을 중심으로 한 원호)과 시각선(묘~유, 1시간 간격, 영침 끝에서 퍼짐).
- 그림자 끝: 지금 시각과 오늘 태양 적위가 만나는 점. 낮(6~18시)에만 보인다.
- 연작 공통: 비녀 바늘(백동), 판본체 요일·날짜, 시간대 낙관(0.382R).
사용: gen_angbu.py <출력.svg> [YYYY MM DD 시 분 초] [--bg-only]"""
import math, sys, datetime
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import glyphs, hands_kr
import gen_hanji as hj
from gen_orloj63 import sun_longitude, KST

C = 227
ORANGE = "#F0501E"
SILVER = "#D8D6CC"
NICKEL_L, NICKEL_D = "#E4E1D6", "#8E8A80"
WD = "월화수목금토일"
R = 150                     # 그릇 반지름
EPS = 23.44
POLE_Y = -0.60              # 영침 끝(극) 세로 위치(R 배수)
RHO_S, RHO_W = 0.58, 1.30   # 하지·동지 원호 반지름(R 배수)


def pol(a, r):
    t = math.radians(a)
    return C + r * math.sin(t), C - r * math.cos(t)


def grid_pt(hour, dec):
    """시각(6~18)과 적위(도)를 그릇 위 점으로. 극에서 아래로 내린 선이 정오, 아침은 왼쪽(그림자는 해 반대편)."""
    k = (dec + EPS) / (2 * EPS)
    rho = (RHO_W + (RHO_S - RHO_W) * k) * R
    a = math.radians((hour - 12) * 15)
    return C + rho * math.sin(a), C + POLE_Y * R + rho * math.cos(a)


def inside(x, y, m=0):
    return math.hypot(x - C, y - C) <= R - m


def declination(lam):
    return math.degrees(math.asin(math.sin(math.radians(EPS)) * math.sin(math.radians(lam))))


def ptstr(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


DEFS = '''<defs>
<radialGradient id="bowl" cx="40%" cy="36%" r="70%"><stop offset="0" stop-color="#4f5a45"/><stop offset=".55" stop-color="#34402f"/><stop offset="1" stop-color="#1a211a"/></radialGradient>
<radialGradient id="lip" cx="62%" cy="66%" r="60%"><stop offset=".85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d6036"/><stop offset=".5" stop-color="#4a361d"/><stop offset="1" stop-color="#6e5430"/></linearGradient>
<filter id="patina" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="7"/><feColorMatrix type="matrix" values="0 0 0 0 .35  0 0 0 0 .55  0 0 0 0 .45  0 0 0 -1.6 1.1"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="shh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="2" dy="2.6" stdDeviation="1.5" flood-color="#000" flood-opacity=".5"/></filter>
<filter id="stamp" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9 .06" numOctaves="2" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 .1  0 0 0 0 .07  0 0 0 0 .03  0 0 0 -1.4 .9"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<clipPath id="bowlc"><circle cx="227" cy="227" r="150"/></clipPath>
</defs>'''


def build(dt, bg_only=False):
    h, m, s = dt.hour, dt.minute, dt.second
    HA, MA, SA = (h % 12) * 30 + m * .5, m * 6 + s * .1, s * 6
    wd, day = dt.weekday(), dt.day
    lam = sun_longitude(dt.replace(tzinfo=KST))
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454 454" width="908" height="908">', DEFS,
         '<rect width="454" height="454" fill="#000"/>',
         f'<circle cx="{C}" cy="{C}" r="227" fill="#0b0a08"/>',
         f'<circle cx="{C}" cy="{C}" r="218" fill="url(#bronze)"/>',
         f'<circle cx="{C}" cy="{C}" r="186" fill="#2a2117"/>',
         f'<circle cx="{C}" cy="{C}" r="218" fill="#000" filter="url(#grain)" opacity=".5"/>']
    # 바깥 띠: 분 눈금(은), 12방위 인덱스(은입사 마름모)
    for i in range(60):
        f5 = i % 5 == 0
        x1, y1 = pol(i * 6, 204 if f5 else 207); x2, y2 = pol(i * 6, 212)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{SILVER}" stroke-width="{1.6 if f5 else .7}" opacity=".85"/>')
    # 12방위: 은 구슬 박음(12시는 두 알)
    for k in range(12):
        if k == 0:
            for da in (-2.4, 2.4):
                x, y = pol(da, 188)
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{SILVER}" stroke="#1a140c" stroke-width=".9"/><circle cx="{x-1.3:.1f}" cy="{y-1.3:.1f}" r="1.4" fill="#fff" opacity=".7"/>')
            continue
        x, y = pol(k * 30, 188)
        rr = 5.2 if k % 3 == 0 else 3.8
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="{SILVER}" stroke="#1a140c" stroke-width=".9"/><circle cx="{x-rr*.3:.1f}" cy="{y-rr*.3:.1f}" r="{rr*.3:.1f}" fill="#fff" opacity=".7"/>')
    # 그릇: 오목면 음영 + 녹청
    o.append(f'<circle cx="{C}" cy="{C}" r="{R+8}" fill="#3a2c1a" stroke="#a88a55" stroke-width="1.4"/>')
    o.append(f'<circle cx="{C}" cy="{C}" r="{R}" fill="url(#bowl)"/>')
    o.append(f'<rect width="454" height="454" fill="#000" filter="url(#patina)" clip-path="url(#bowlc)" opacity=".35"/>')
    o.append(f'<circle cx="{C}" cy="{C}" r="{R}" fill="url(#lip)"/>')
    # 은입사 격자
    g = ['<g clip-path="url(#bowlc)" fill="none" stroke="#CFCCBE" stroke-linecap="round">']
    for i in range(13):                       # 동지(황경 270) → 하지(90), 15도 간격
        dec = declination(270 + 15 * i)
        major = i in (0, 6, 12)
        g.append(f'<polyline points="{ptstr(grid_pt(6 + t * .3, dec) for t in range(41))}" stroke-width="{1.1 if major else .55}" opacity="{.85 if major else .5}"/>')
    for hr in range(6, 19):
        major = hr % 3 == 0
        g.append(f'<polyline points="{ptstr(grid_pt(hr, -EPS + 2 * EPS * t / 30) for t in range(31))}" stroke-width="{1.1 if major else .55}" opacity="{.85 if major else .5}"/>')
    g.append('</g>')
    o.append("".join(g))
    # 절기 이름(판본체, 작게): 왼쪽 하지·춘분·동지, 오른쪽 하지·추분·동지 — 원호가 그릇 안으로 들어온 첫 자리
    for word, dec, side in (("하지", EPS, -1), ("춘분", 0, -1), ("동지", -EPS, -1), ("하지", EPS, 1), ("추분", 0, 1), ("동지", -EPS, 1)):
        hr = 6.0 if side < 0 else 18.0
        while True:
            x, y = grid_pt(hr, dec)
            if inside(x, y, 24):
                break
            hr -= .05 * side
        sz = 10.5
        x0 = x - sz * 1.05 - side * 4
        for j, ch in enumerate(word):
            o.append(glyphs.render(ch, x0 + j * sz * 1.1, y + 5, sz, "#E6E2D2"))
    # 영침: 북쪽 가장자리에서 극(원호 중심)까지
    o.append(f'<g filter="url(#shh)"><polygon points="{C-2.2},{C-R-6} {C+2.2},{C-R-6} {C+.6},{C+POLE_Y*R} {C-.6},{C+POLE_Y*R}" fill="#B9A06A" stroke="#2a1f10" stroke-width=".8"/>'
             f'<rect x="{C-9}" y="{C-R-12}" width="18" height="7" rx="1.5" fill="#8a6a3a" stroke="#2a1f10" stroke-width=".8"/></g>')
    # 6시 요일·날짜 패
    px, py, pw, ph = C - 34, C + R - 40, 68, 30
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="2" fill="#15130e" stroke="#B9A06A" stroke-width="1.2"/>'
             f'<line x1="{px+28}" y1="{py+5}" x2="{px+28}" y2="{py+ph-5}" stroke="#B9A06A" stroke-width=".7" opacity=".7"/>')
    if bg_only:
        o.append('</svg>')
        return "\n".join(o)
    d = f"{day:02d}"
    o.append(glyphs.render(WD[wd], px + 4, py + 5, 20, "#E6E2D2")
             + glyphs.render_digits(d, px + 28 + 20, py + 4.5, 21, "#E6E2D2", gap=2.5))
    # 그림자 끝(낮에만): 오늘 적위 원호 + 지금 시각 자리
    hr = h + m / 60 + s / 3600
    if 6 <= hr <= 18:
        dec = declination(lam)
        sx, sy = grid_pt(hr, dec)
        o.append(f'<polyline points="{ptstr(grid_pt(6 + t * .3, dec) for t in range(41))}" fill="none" stroke="#F2DC97" stroke-width="1.3" opacity=".55" clip-path="url(#bowlc)"/>')
        o.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="7.5" fill="#F2DC97" opacity=".22"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="3.6" fill="#F2DC97" stroke="#2a1f10" stroke-width=".8"/>')
    # 낙관(연작 공통 자리)
    word = hj.time_word(dt)
    cs, gap, pad = 20, 2.5, 5
    sh = pad * 2 + cs * len(word) + gap * (len(word) - 1); sw = cs + pad * 2
    nx, ny = C + hj.SEAL[0], C + hj.SEAL[1]
    seal = (f'<rect x="{nx-sw/2}" y="{ny-sh/2}" width="{sw}" height="{sh}" rx="3" fill="{ORANGE}"/>'
            f'<rect x="{nx-sw/2+2.6}" y="{ny-sh/2+2.6}" width="{sw-5.2}" height="{sh-5.2}" rx="1.6" fill="none" stroke="#FBF3EA" stroke-width="1"/>')
    for j, ch in enumerate(word):
        seal += glyphs.render(ch, nx - cs / 2, ny - sh / 2 + pad + j * (cs + gap), cs, "#FBF3EA")
    o.append(f'<g transform="rotate(-2 {nx} {ny})" filter="url(#stamp)" opacity=".88">{seal}</g>')
    # 바늘(백동 비녀) + 초침
    o.append(hands_kr.hand2(HA, C, C, length=118, bud_w=9, shaft_w=4.3, shaft_ratio=.58, tail=12, bead_r=3.4, light=NICKEL_L, dark=NICKEL_D, edge="#15110a"))
    o.append(hands_kr.hand2(MA, C, C, length=196, bud_w=6, shaft_w=3.1, shaft_ratio=.66, tail=14, bead_r=0, light=NICKEL_L, dark=NICKEL_D, edge="#15110a"))
    o.append(f'<g transform="translate({C} {C}) rotate({SA})" filter="url(#shh)"><rect x="-.8" y="-208" width="1.6" height="232" fill="{ORANGE}"/>'
             f'<circle cx="0" cy="24" r="3" fill="{ORANGE}"/></g>')
    o.append(f'<circle cx="{C}" cy="{C}" r="6" fill="{NICKEL_L}" stroke="#3a352c" stroke-width=".8"/><circle cx="{C}" cy="{C}" r="2" fill="{ORANGE}"/>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    bg_only = "--bg-only" in sys.argv[2:]
    a = [int(x) for x in sys.argv[2:] if not x.startswith("--")]
    dt = datetime.datetime(*(a if a else (2026, 11, 28, 10, 9, 36)))
    open(sys.argv[1], "w").write(build(dt, bg_only=bg_only))
    print("ok", sys.argv[1])
