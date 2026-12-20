# 창호·천문 — 가민 시계판

[English](README.md)

454×454 원형 AMOLED 가민 시계(Approach S70·S72 47mm, fēnix 8·9 47mm, epix Pro 51mm, Forerunner 965·970·570 47mm, Venu 3·4, MARQ 3세대, D2 Mach 2, Descent Mk3i 51mm)용 아날로그 시계판입니다. 우리 옛것에서 따온 판 세 가지가 있고, 화면이 켜질 때마다 다음 판으로 넘어갑니다.

| 창호 | 앙부일구 | 천문 |
|---|---|---|
| ![창호](docs/changho.png) | ![앙부일구](docs/angbu.png) | ![천문](docs/cheonmun.png) |

- **창호** — 한지 창. 족자에 요일과 날짜가 있고, 붉은 낙관이 때(새벽녘·아침·한낮·해거름·저녁·한밤)를 알려 줍니다.
- **앙부일구** — 조선의 솥 모양 해시계. 해가 지금 있는 자리에 맞춰 동지선과 하지선 사이를 움직입니다. 영침 왼쪽에 요일, 오른쪽에 날짜가 있습니다.
- **천문** — 로마 숫자 시각, 24절기 띠와 지금 해의 자리, 달의 모양.
- **12개 언어** — 요일과 때 낙관 글자가 시계 언어(한국어·영어·일본어·중국어 간체/번체·스페인어·프랑스어·독일어·이탈리아어·포르투갈어·러시아어·베트남어)를 따르고, 시계판 설정에서 직접 고를 수도 있습니다.

해와 달의 위치는 마지막으로 잡힌 위치를 기준으로 시계가 직접 계산합니다(위치가 없으면 서울).

## 빌드

[Connect IQ SDK](https://developer.garmin.com/connect-iq/sdk/) 9.x와 개발자 키가 필요합니다.

```sh
monkeyc -d approachs7047mm -f app/monkey.jungle -y <개발자 키> -o build/changho.prg -w
```

`build/changho.prg`를 시계의 `GARMIN/Apps/`에 복사합니다(USB·MTP).

## 그림 다시 굽기

`app/resources/`의 배경·스프라이트·비트맵 글꼴은 생성물입니다. 다시 만들려면 Python 3(Pillow·NumPy), Chromium(SVG 렌더링), [NOTICE.md](NOTICE.md)의 글꼴이 필요합니다.

```sh
CHROME=chromium python3 tools/bake_assets.py            # 전부
CHROME=chromium python3 tools/bake_assets.py --angbu-only
```

`mock/`에는 굽기에 쓰는 SVG 생성기와 이전 시안이 있습니다.

## 라이선스

코드와 그림: [GNU GPL v2 이상](LICENSE)(GPL-2.0-or-later). 자유롭게 나누고 고칠 수 있지만, 고쳐서 배포하는 판도 같은 사용권으로 소스를 공개해야 합니다. v1.0.0까지 공개한 판은 MIT입니다. 외부 글꼴: [NOTICE.md](NOTICE.md).
