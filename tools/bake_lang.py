#!/usr/bin/env python3
"""한국어 외 언어의 요일·낙관 비트맵을 굽는다.

언어마다 다음을 만든다.
- 창호 족자 요일 7장
- 천문 창 요일 7장
- 앙부일구 구면 투영 요일 7장
- 창호 낙관 6장(때 이름)

결과물:
- app/resources/drawables/lang/ 아래 PNG와 lang.xml
- app/source/LangRes.mc(리소스 ID와 앙부일구 위치표)

한국어(언어 0)는 기존 글꼴·스프라이트를 그대로 쓰므로 여기서 굽지 않는다.
글꼴은 Noto Serif CJK Bold(OFL)를 쓴다. 이 글꼴은 라틴·키릴·베트남어 글자도 모두 담고 있다.
단, 라틴·키릴 문자의 족자·천문 요일만은 Liberation Sans Narrow Bold(OFL)로 굽는다.
칸 폭이 30px 안팎이라 세리프 세 글자는 높이 8px에 그치고 가는 획이 사라지기 때문이다.

시계는 비트맵의 반투명 픽셀을 투명/불투명 두 단계로 잘라 그린다. 그래서 족자·천문
라틴·키릴 요일은 잉크 픽셀만 불투명하게 남기고, 가장자리 색은 그 자리의 배경 그림과 미리 섞는다.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mock"))
import bake_assets as ba  # noqa: E402
import compose_angbu_warp as caw  # noqa: E402
import gen_angbu_v8 as g8  # noqa: E402

ROOT = ba.ROOT
OUT_DIR = ROOT / "app" / "resources" / "drawables" / "lang"
LANGRES_MC = ROOT / "app" / "source" / "LangRes.mc"
META_PATH = ROOT / "tools" / "lang_meta.json"

FONT_TTC = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
LAT_FONT = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf"
BG_DIR = ROOT / "app" / "resources" / "drawables"
TTC_INDEX = {"JP": 0, "KR": 1, "SC": 2, "TC": 3}
SS = 4  # 평면 비트맵 초과 표본 배율

# 언어 번호는 LangRes.mc·설정 목록과 같다. 0=한국어(굽지 않음)
# 요일은 Gregorian day_of_week - 1 순서(0=일요일)
# 때 이름은 새벽녘·아침·한낮·해거름·저녁·한밤 순서(HanjiRenderer.timeWordIndex), 라틴·키릴은 5자 이내(넘치면 약어)
LANGS = [
    None,
    ("eng", "KR", False, ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"],
     ["DAWN", "MORN", "NOON", "DUSK", "EVE", "NIGHT"]),
    ("jpn", "JP", True, list("日月火水木金土"), list("暁朝昼暮夕夜")),
    ("chs", "SC", True, list("日一二三四五六"), list("晨朝午暮夕夜")),
    ("cht", "TC", True, list("日一二三四五六"), list("晨朝午暮夕夜")),
    ("spa", "KR", False, ["DOM", "LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB"],
     ["ALBA", "MAÑ.", "DÍA", "OCASO", "TARDE", "NOCHE"]),
    ("fre", "KR", False, ["DIM", "LUN", "MAR", "MER", "JEU", "VEN", "SAM"],
     ["AUBE", "MATIN", "MIDI", "CRÉP.", "SOIR", "NUIT"]),
    ("deu", "KR", False, ["SO", "MO", "DI", "MI", "DO", "FR", "SA"],
     ["FRÜHE", "VORM.", "MITT.", "DÄMM.", "ABEND", "NACHT"]),
    ("ita", "KR", False, ["DOM", "LUN", "MAR", "MER", "GIO", "VEN", "SAB"],
     ["ALBA", "MATT.", "MEZZ.", "TRAM.", "SERA", "NOTTE"]),
    ("por", "KR", False, ["DOM", "SEG", "TER", "QUA", "QUI", "SEX", "SÁB"],
     ["ALVA", "MANHÃ", "DIA", "OCASO", "SERÃO", "NOITE"]),
    ("rus", "KR", False, ["ВС", "ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ"],
     ["ЗАРЯ", "УТРО", "ДЕНЬ", "ЗАКАТ", "ВЕЧЕР", "НОЧЬ"]),
    ("vie", "KR", False, ["CN", "T2", "T3", "T4", "T5", "T6", "T7"],
     ["SỚM", "SÁNG", "TRƯA", "CHIỀU", "TỐI", "ĐÊM"]),
]

INK = (0x1F, 0x23, 0x28)
ORLOJ_IVORY = (0xF1, 0xE6, 0xB8)
ORLOJ_SAT = (0x8C, 0xB8, 0xFF)
ORLOJ_SUN = (0xFF, 0x7A, 0x6B)
ANGBU_TEXT = (0xE6, 0xE2, 0xD2)
SEAL_RED = (0xF0, 0x50, 0x1E)
SEAL_TEXT = (0xFB, 0xF3, 0xEA)

# 칸 크기(1배 px): (캔버스 폭, 캔버스 높이, 글자 최대 폭, 한자 최대 높이, 라틴 최대 높이)
# 창호 족자 요일 칸: 한지 폭 35px, 한글 글자 27px 자리(중심 y = SCROLL_TOP + 28)
HANJI_BOX = (34, 30, 31, 25, 16)
# 천문 창 요일 칸: 폭 33px(wx..wx+33), 창 높이 46px
ORLOJ_BOX = (32, 32, 29, 24, 16)
# 라틴·키릴 요일(좁은 고딕)의 글자 최대 폭: 칸 안쪽 폭까지 쓴다
HANJI_LAT_W = 31
# 이 알파 미만의 가장자리 픽셀은 버린다(시계는 반투명을 두 단계로 자르므로 직접 정한다)
LAT_ALPHA_MIN = 48
ORLOJ_LAT_W = 27
# 비트맵 왼쪽 위 화면 좌표. 렌더러가 중심 - 크기/2(정수 나눗셈)로 그리는 자리와 같아야 한다.
#   창호: (SCROLL_CX, SCROLL_TOP + 28) = (305, 173), 천문: (WIN_WD_CX, WIN_CY) = (280, 227)
HANJI_ORIGIN = (305 - HANJI_BOX[0] // 2, 173 - HANJI_BOX[1] // 2)
ORLOJ_ORIGIN = (280 - ORLOJ_BOX[0] // 2, 227 - ORLOJ_BOX[1] // 2)
# 앙부일구 요일 패: 72x72 안쪽, 한글 글자 64px 자리
ANGBU_FIT = (62, 56, 30)
# 낙관: 한자권은 한 글자 정사각형(한글 낙관과 같은 폭 45), 라틴·키릴은 가로로 긴 낙관
SEAL_W = 45
SEAL_CJK_INK = 28
SEAL_LAT_CAP = 18
SEAL_LAT_MAXW = 84   # 5자 이내 단어. 낙관 오른쪽 끝이 시계 중심(227)에 닿지 않게
SEAL_PAD_X = 11


def font(script: str, px: float) -> ImageFont.FreeTypeFont:
    if script == "LAT":
        return ImageFont.truetype(LAT_FONT, max(1, int(round(px))))
    return ImageFont.truetype(FONT_TTC, max(1, int(round(px))), index=TTC_INDEX[script])


def fit_size(text: str, script: str, max_w: float, max_h: float, ss: int) -> int:
    """잉크 상자가 max_w x max_h 안에 드는 가장 큰 글꼴 크기(ss배 px)."""
    lo, hi = 4, int(max(max_w, max_h) * ss * 3)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        x0, y0, x1, y1 = font(script, mid).getbbox(text)
        if (x1 - x0) <= max_w * ss and (y1 - y0) <= max_h * ss:
            lo = mid
        else:
            hi = mid - 1
    return lo


def group_fit(texts, script, max_w, max_h, ss):
    """한 언어의 요일 7개(또는 때 이름 6개)가 같은 크기·같은 기준선이 되도록
    모두 들어가는 가장 큰 크기와, 묶음 전체 잉크 상자의 세로 중심을 돌려준다."""
    size = min(fit_size(t, script, max_w, max_h, ss) for t in texts)
    f = font(script, size)
    ys = [f.getbbox(t) for t in texts]
    return size, (min(b[1] for b in ys) + max(b[3] for b in ys)) / 2.0


def draw_centered(img: Image.Image, text: str, script: str, size: int, color, cx: float, cy: float, ymid: float):
    """가로는 글자 잉크 중심, 세로는 묶음 잉크 중심(ymid)을 (cx, cy)에 맞춰 그린다."""
    f = font(script, size)
    x0, _, x1, _ = f.getbbox(text)
    ImageDraw.Draw(img).text((cx - (x0 + x1) / 2.0, cy - ymid), text, font=f, fill=color + (255,))


def flat_label(text, group, script, cjk, box, color) -> Image.Image:
    cw, ch, max_w, max_h_cjk, max_h_lat = box
    big = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    size, ymid = group_fit(group, script, max_w, max_h_cjk if cjk else max_h_lat, SS)
    draw_centered(big, text, script, size, color, cw * SS / 2.0, ch * SS / 2.0, ymid)
    return big.resize((cw, ch), Image.Resampling.LANCZOS)


def lat_label(text, group, box, max_w, color, bg_name, origin) -> Image.Image:
    """라틴·키릴 요일: 좁은 고딕으로 칸 폭까지 키우고, 잉크 픽셀만 배경과 섞은 불투명 색으로 굽는다."""
    cw, ch, _, _, max_h_lat = box
    big = Image.new("RGBA", (cw * SS, ch * SS), (0, 0, 0, 0))
    size, ymid = group_fit(group, "LAT", max_w, max_h_lat, SS)
    draw_centered(big, text, "LAT", size, color, cw * SS / 2.0, ch * SS / 2.0, ymid)
    ink = big.resize((cw, ch), Image.Resampling.LANCZOS)
    # 배경 전체를 불투명하게 깔면 시계에 표시되는 배경(팔레트·디더링을 거친 색)과 경계가 생긴다.
    # 그래서 잉크가 닿은 픽셀만 불투명하게 남기고, 그 색은 배경과 미리 섞어 테두리를 부드럽게 한다.
    mixed = Image.alpha_composite(bg_patch(bg_name, origin, cw, ch), ink)
    keep = ink.getchannel("A").point(lambda a: 255 if a >= LAT_ALPHA_MIN else 0)
    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    out.paste(mixed, (0, 0), keep)
    return out


_BG_PATCHES = {}


def bg_patch(bg_name, origin, cw, ch) -> Image.Image:
    key = (bg_name, origin, cw, ch)
    if key not in _BG_PATCHES:
        ox, oy = origin
        with Image.open(BG_DIR / bg_name) as bg:
            _BG_PATCHES[key] = bg.crop((ox, oy, ox + cw, oy + ch)).convert("RGBA")
    return _BG_PATCHES[key]


def seal_image(text, group, script, cjk) -> Image.Image:
    if cjk:
        w = SEAL_W
        size, ymid = group_fit(group, script, SEAL_CJK_INK, SEAL_CJK_INK, SS)
    else:
        size, ymid = group_fit(group, script, SEAL_LAT_MAXW, SEAL_LAT_CAP, SS)
        x0, _, x1, _ = font(script, size).getbbox(text)
        w = max(SEAL_W, int(round((x1 - x0) / SS + 2 * SEAL_PAD_X)))
        w += w % 2  # 가운데 정렬이 반 픽셀 어긋나지 않게 짝수 폭
    h = SEAL_W
    big = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), radius=4 * SS, fill=SEAL_RED + (255,))
    d.rounded_rectangle((4 * SS, 4 * SS, (w - 4) * SS - 1, (h - 4) * SS - 1), radius=2 * SS,
                        outline=SEAL_TEXT + (255,), width=SS)
    draw_centered(big, text, script, size, SEAL_TEXT, w * SS / 2.0, h * SS / 2.0, ymid)
    return big.resize((w, h), Image.Resampling.LANCZOS)


def angbu_sprite(text, group, script, cjk):
    pw, ph = ba.ANGBU_WD_PW, ba.ANGBU_WD_PH
    fw, fh = pw + 6, ph + 6
    ss = caw.SS
    max_w, max_h_cjk, max_h_lat = ANGBU_FIT
    W, H = int(fw * ss), int(fh * ss)
    flat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    size, ymid = group_fit(group, script, max_w, max_h_cjk if cjk else max_h_lat, ss)
    draw_centered(flat, text, script, size, ANGBU_TEXT, W / 2.0, H / 2.0, ymid)
    wcx, wcy = g8.C - ba.ANGBU_WD_DX, g8.C + ba.ANGBU_ROW_DY
    spr, ox, oy = ba.warp_sprite_1x(flat, wcx, wcy, fw, fh)
    return ba.tune(spr), ox, oy


def orloj_color(i):
    return ORLOJ_SUN if i == 0 else (ORLOJ_SAT if i == 6 else ORLOJ_IVORY)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.png"):
        old.unlink()
    xml = ['<drawables>']
    meta = {}
    total = 0
    for li, spec in enumerate(LANGS):
        if spec is None:
            continue
        code, script, cjk, wds, words = spec
        assert len(wds) == 7 and len(words) == 6, code
        m = {"code": code, "angbu": []}
        for i, t in enumerate(wds):
            if cjk:
                labels = (("hw", flat_label(t, wds, script, cjk, HANJI_BOX, INK)),
                          ("ow", flat_label(t, wds, script, cjk, ORLOJ_BOX, orloj_color(i))))
            else:
                labels = (("hw", lat_label(t, wds, HANJI_BOX, HANJI_LAT_W, INK,
                                                  "bg_hanji.png", HANJI_ORIGIN)),
                          ("ow", lat_label(t, wds, ORLOJ_BOX, ORLOJ_LAT_W, orloj_color(i),
                                                  "bg_orloj.png", ORLOJ_ORIGIN)))
            for kind, img in labels:
                name = f"l{li:02d}_{kind}{i}"
                img.save(OUT_DIR / f"{name}.png", optimize=True)
                # 라틴·키릴 요일은 배경과 미리 섞은 가장자리 색이 팔레트 색으로 뭉개지지 않게 자동 팔레트를 끈다.
                attr = "" if cjk else ' automaticPalette="false"'
                xml.append(f'    <bitmap id="L{li:02d}{kind.upper()}{i}" filename="{name}.png"{attr}/>')
            spr, ox, oy = angbu_sprite(t, wds, script, cjk)
            name = f"l{li:02d}_aw{i}"
            spr.save(OUT_DIR / f"{name}.png", optimize=True)
            xml.append(f'    <bitmap id="L{li:02d}AW{i}" filename="{name}.png"/>')
            m["angbu"].append([ox, oy, spr.width, spr.height])
        for i, t in enumerate(words):
            img = seal_image(t, words, script, cjk)
            name = f"l{li:02d}_sl{i}"
            img.save(OUT_DIR / f"{name}.png", optimize=True)
            xml.append(f'    <bitmap id="L{li:02d}SL{i}" filename="{name}.png"/>')
        meta[li] = m
    xml.append('</drawables>')
    (OUT_DIR / "lang.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    for p in OUT_DIR.glob("*.png"):
        total += p.stat().st_size
    META_PATH.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_langres(meta)
    print(f"lang bitmaps baked: {len(list(OUT_DIR.glob('*.png')))} files ({total} bytes)")


def write_langres(meta):
    langs = sorted(meta)

    def table(fn, kind, n):
        out = [f"    function {fn}(lang as Number, i as Number) as ResourceId {{", "        switch (lang) {"]
        for li in langs:
            ids = ", ".join(f"Rez.Drawables.L{li:02d}{kind}{k}" for k in range(n))
            out.append(f"            case {li}: return [ {ids} ][i];")
        last = langs[-1]
        out[-1] = out[-1].replace(f"case {last}:", "default:")
        out += ["        }", "    }", ""]
        return out

    lines = [
        "// tools/bake_lang.py가 만든 파일이다. 손으로 고치지 않는다.",
        "import Toybox.Lang;",
        "import Toybox.WatchUi;",
        "",
        "module LangRes {",
        "",
        "    // 언어 번호: 0=한국어(기존 글꼴), 1=eng 2=jpn 3=chs 4=cht 5=spa 6=fre 7=deu 8=ita 9=por 10=rus 11=vie",
        f"    const COUNT = {len(LANGS)};",
        "",
    ]
    lines += table("hanjiWd", "HW", 7)
    lines += table("orlojWd", "OW", 7)
    lines += table("angbuWd", "AW", 7)
    lines += table("seal", "SL", 6)
    lines.append("    // 앙부일구 요일 스프라이트 좌상단 [x, y]")
    lines.append("    function angbuWdPos(lang as Number, i as Number) as Array<Number> {")
    lines.append("        switch (lang) {")
    for li in langs:
        pos = ", ".join(f"[{a[0]}, {a[1]}]" for a in meta[li]["angbu"])
        lines.append(f"            case {li}: return [ {pos} ][i] as Array<Number>;")
    lines[-1] = lines[-1].replace(f"case {langs[-1]}:", "default:")
    lines += ["        }", "    }", "}", ""]
    LANGRES_MC.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
