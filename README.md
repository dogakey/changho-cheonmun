# Changho · Cheonmun — a Korean heritage watch face for Garmin

[한국어](README.ko.md)

An analog watch face for Garmin watches with a 454×454 round AMOLED screen (Approach S70/S72 47mm, fēnix 8/9 47mm, epix Pro 51mm, Forerunner 965/970/570 47mm, Venu 3/4, MARQ Gen 3, D2 Mach 2, Descent Mk3i 51mm) with three dials inspired by Korean heritage. Each time the screen wakes, it moves on to the next dial.

| Changho (paper window) | Angbu-ilgu (sundial) | Cheonmun (astronomical) |
|---|---|---|
| ![Changho](docs/changho.png) | ![Angbu-ilgu](docs/angbu.png) | ![Cheonmun](docs/cheonmun.png) |

- **Changho** — a hanji paper window. A hanging scroll shows the weekday and date, and a red seal names the time of day (dawn, morning, midday, dusk, evening, night).
- **Angbu-ilgu** — the bowl sundial of the Joseon dynasty. The sun moves across the bowl at its real position for your location, between the winter and summer solstice lines. Weekday on the left of the gnomon, date on the right.
- **Cheonmun** — an astronomical dial with Roman numerals, a ring of the 24 solar terms with the sun's current position, and the moon phase.
- **12 display languages** — the weekday and the time-of-day seal follow the watch language (Korean, English, Japanese, Chinese simplified and traditional, Spanish, French, German, Italian, Portuguese, Russian, Vietnamese), or a language chosen in the face settings.

Sun and moon positions are computed on the watch from the last known location (Seoul if none). Labels are Korean.

## Build

Requires the [Connect IQ SDK](https://developer.garmin.com/connect-iq/sdk/) 9.x and your own developer key.

```sh
monkeyc -d approachs7047mm -f app/monkey.jungle -y <your developer_key> -o build/changho.prg -w
```

Copy `build/changho.prg` into `GARMIN/Apps/` on the watch (USB / MTP).

## Rebuilding the artwork

The backgrounds, sprites and bitmap fonts in `app/resources/` are generated. To regenerate them you need Python 3 with Pillow and NumPy, Chromium (for SVG rendering), and the fonts listed in [NOTICE.md](NOTICE.md):

```sh
CHROME=chromium python3 tools/bake_assets.py            # everything
CHROME=chromium python3 tools/bake_assets.py --angbu-only
```

`mock/` holds the SVG generators the baker uses, plus earlier design studies.

## License

Code and artwork: [GNU GPL v2 or later](LICENSE) (GPL-2.0-or-later). You may share and change it, but versions you distribute must stay open under the same license. Releases up to v1.0.0 were published under MIT. Third-party fonts: see [NOTICE.md](NOTICE.md).
