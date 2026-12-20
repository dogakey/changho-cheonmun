# Third-party fonts

Some bitmap fonts in `app/resources/fonts/` were rendered from these fonts. The fonts themselves are not included in this repository.

| Bitmap font | Source font | License |
|---|---|---|
| `orloj_wd_27` | Noto Serif CJK KR | SIL Open Font License 1.1 |
| `orloj_dig_29` | DejaVu Serif | Bitstream Vera / DejaVu license (free) |

The weekday and seal bitmaps for the other display languages (`app/resources/drawables/lang/`, made by `tools/bake_lang.py`) were rendered from Noto Serif CJK Bold and Liberation Sans Narrow Bold, both under the SIL Open Font License 1.1.

The Changho and Angbu-ilgu weekday, digit and seal glyphs are drawn as vector paths in `mock/glyphs.py` and need no external font.
