#!/usr/bin/env python3
"""Build the five landing pages and sitemap.xml. Run: python3 _build/build_landing.py

Edit the text in PAGES, then run this again. privacy/ and support/ are plain HTML files.
"""
from html import escape
from pathlib import Path

from build_guides import LANGS as GUIDE_LANGS, sitemap_paths

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://marinecats.enheart.me/"

PAGES = {
    "en": dict(
        dir="", label="English", nav="Language",
        title="Dive Phone — Underwater Housing Dive Camera for iPhone",
        h1="Underwater housing dive camera",
        lead="A camera app for iPhone inside a dive housing. Control it with the housing's physical buttons.",
        store="Download on the App Store", feat="Features",
        features=[
            "Physical button control for photo, video, zoom and exposure",
            "Still photos while you record video",
            "Large single-tap tiles for pointer-style housings",
            "Automatic screen dimming to save battery",
            "Vacuum seal check with the iPhone barometer before the dive",
            "Automatic albums for each dive",
            "Lock Screen capture",
            "Button practice on land",
        ],
        priv_h="Private by design",
        priv="No account, no ads, no tracking. Dive Phone does not upload your photos or videos to us.",
        req="Requires an iPhone with iOS 26 or later. Made for SeaFrogs SF-PH-08, SF-PH-01 Pro and SF-PH-02 housings.",
        note="The vacuum check and the visual signals are extra aids. They do not replace your housing maker's leak test, an SMB, a dive light or a whistle. Dive Phone is an independent app. It is not affiliated with SeaFrogs.",
        sister="More apps from Enheart", ub="corrects the color of underwater photos and videos", bb="dive logbook for scuba divers and freedivers",
        support="Support", privacy="Privacy Policy"),
    "ko": dict(
        dir="ko/", label="한국어", nav="언어",
        title="Dive Phone — 아이폰 수중 하우징 카메라",
        h1="수중 하우징 다이빙 카메라",
        lead="다이빙 하우징에 넣은 iPhone을 위한 카메라 앱입니다. 하우징의 물리 버튼으로 조작하세요.",
        store="App Store에서 받기", feat="주요 기능",
        features=[
            "사진, 동영상, 줌, 노출을 물리 버튼으로 조작",
            "동영상 녹화 중 사진 촬영",
            "포인터 방식 하우징을 위한 큰 원탭 타일",
            "배터리를 아끼는 화면 자동 어둡게 하기",
            "입수 전 iPhone 기압계로 진공 씰 점검",
            "다이빙별 자동 앨범",
            "잠금 화면 촬영",
            "육상 버튼 연습",
        ],
        priv_h="개인정보를 지키는 설계",
        priv="계정, 광고, 추적이 없습니다. Dive Phone은 사진과 영상을 개발자에게 업로드하지 않습니다.",
        req="iOS 26 이상의 iPhone이 필요합니다. SeaFrogs SF-PH-08, SF-PH-01 Pro, SF-PH-02 하우징에 맞춰 만들었습니다.",
        note="진공 점검과 시각 신호는 보조 기능입니다. 하우징 제조사의 누수 테스트, SMB, 다이브 라이트, 호루라기를 대체하지 않습니다. Dive Phone은 독립적으로 만든 앱이며 SeaFrogs와 제휴 관계가 없습니다.",
        sister="Enheart의 다른 앱", ub="수중 사진과 영상의 색을 보정하는 앱", bb="스쿠버·프리다이버를 위한 다이브 로그북",
        support="지원", privacy="개인정보 처리방침"),
    "zh-Hans": dict(
        dir="zh-hans/", label="简体中文", nav="语言",
        title="Dive Phone — iPhone 水下防水壳相机",
        h1="水下防水壳潜水相机",
        lead="为装在潜水防水壳中的 iPhone 设计的相机 App。使用防水壳的实体按键操作。",
        store="在 App Store 下载", feat="主要功能",
        features=[
            "用实体按键控制照片、视频、变焦和曝光",
            "录像时拍摄照片",
            "为光标式防水壳提供大尺寸单击按钮",
            "自动调暗屏幕以节省电量",
            "下水前用 iPhone 气压计检测真空密封",
            "按潜次自动建立相册",
            "锁定屏幕拍摄",
            "陆地按键练习",
        ],
        priv_h="重视隐私的设计",
        priv="无需账户，没有广告，没有跟踪。Dive Phone 不会将您的照片或视频上传给我们。",
        req="需要运行 iOS 26 或更高版本的 iPhone。针对 SeaFrogs SF-PH-08、SF-PH-01 Pro 和 SF-PH-02 防水壳设计。",
        note="真空检测和视觉信号仅为辅助功能，不能替代防水壳厂商的漏水测试、SMB、潜水手电或哨子。Dive Phone 是独立开发的 App，与 SeaFrogs 没有关联。",
        sister="Enheart 的其他 App", ub="水下照片与视频调色", bb="潜水日志",
        support="支持", privacy="隐私政策"),
    "zh-Hant": dict(
        dir="zh-hant/", label="繁體中文", nav="語言",
        title="Dive Phone — iPhone 水下防水殼相機",
        h1="水下防水殼潛水相機",
        lead="為裝在潛水防水殼中的 iPhone 設計的相機 App。使用防水殼的實體按鍵操作。",
        store="在 App Store 下載", feat="主要功能",
        features=[
            "用實體按鍵控制照片、影片、變焦和曝光",
            "錄影時拍攝照片",
            "為游標式防水殼提供大尺寸單擊按鈕",
            "自動調暗螢幕以節省電力",
            "下水前用 iPhone 氣壓計檢測真空密封",
            "依潛次自動建立相簿",
            "鎖定畫面拍攝",
            "陸地按鍵練習",
        ],
        priv_h="重視隱私的設計",
        priv="無需帳號，沒有廣告，沒有追蹤。Dive Phone 不會將您的照片或影片上傳給我們。",
        req="需要執行 iOS 26 或以上版本的 iPhone。針對 SeaFrogs SF-PH-08、SF-PH-01 Pro 和 SF-PH-02 防水殼設計。",
        note="真空檢測和視覺訊號僅為輔助功能，不能取代防水殼廠商的漏水測試、SMB、潛水手電筒或哨子。Dive Phone 是獨立開發的 App，與 SeaFrogs 沒有關聯。",
        sister="Enheart 的其他 App", ub="水下照片與影片調色", bb="潛水日誌",
        support="支援", privacy="隱私權政策"),
    "es": dict(
        dir="es/", label="Español", nav="Idioma",
        title="Dive Phone — Cámara submarina para iPhone con carcasa",
        h1="Cámara de buceo para carcasa submarina",
        lead="Una app de cámara para el iPhone dentro de una carcasa de buceo. Contrólala con los botones físicos de la carcasa.",
        store="Descargar en el App Store", feat="Funciones",
        features=[
            "Botones físicos para foto, video, zoom y exposición",
            "Fotos mientras grabas video",
            "Botones grandes de un toque para carcasas con puntero",
            "Atenuación automática de la pantalla para ahorrar batería",
            "Prueba de vacío con el barómetro del iPhone antes de bucear",
            "Álbumes automáticos por inmersión",
            "Captura desde la pantalla bloqueada",
            "Práctica de botones en tierra",
        ],
        priv_h="Privacidad desde el diseño",
        priv="Sin cuenta, sin anuncios y sin seguimiento. Dive Phone no nos envía tus fotos ni tus videos.",
        req="Requiere un iPhone con iOS 26 o posterior. Pensada para las carcasas SeaFrogs SF-PH-08, SF-PH-01 Pro y SF-PH-02.",
        note="La prueba de vacío y las señales visuales son ayudas adicionales. No sustituyen la prueba de fugas del fabricante de la carcasa, una boya SMB, una linterna de buceo ni un silbato. Dive Phone es una app independiente y no está afiliada a SeaFrogs.",
        sister="Más apps de Enheart", ub="corrección de color de fotos y videos submarinos", bb="diario de buceo",
        support="Soporte", privacy="Política de privacidad"),
}


def render(lang, p):
    t = {k: escape(v) for k, v in p.items() if isinstance(v, str)}
    up = "../" if p["dir"] else ""
    home = up or "./"
    url = SITE + p["dir"]
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{code}" href="{SITE}{q["dir"]}">' for code, q in PAGES.items())
    langs = "\n".join(
        f'      <li><a href="{(up + q["dir"]) or "./"}" hreflang="{code}" lang="{code}"'
        f'{" aria-current=" + chr(34) + "page" + chr(34) if code == lang else ""}>{q["label"]}</a></li>'
        for code, q in PAGES.items())
    feats = "\n".join(f"      <li>{escape(f)}</li>" for f in p["features"])
    guides = ""
    if lang in GUIDE_LANGS:
        guides = f'  <section>\n    <h2><a href="guides/">{GUIDE_LANGS[lang]["index_title"]}</a></h2>\n    <p>{GUIDE_LANGS[lang]["index_lead"]}</p>\n  </section>\n\n'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{t["lead"]}">
  <link rel="canonical" href="{url}">
{alts}
  <link rel="alternate" hreflang="x-default" href="{SITE}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Dive Phone">
  <meta property="og:title" content="{t["title"]}">
  <meta property="og:description" content="{t["lead"]}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/icon-640.jpg">
  <meta name="twitter:card" content="summary">
  <link rel="icon" type="image/png" href="{up}assets/favicon.png">
  <link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{up}landing.css">
</head>
<body>
  <header class="top">
    <a class="brand" href="{home}"><img src="{up}assets/apple-touch-icon.png" width="36" height="36" alt="">Dive Phone</a>
    <nav aria-label="{t["nav"]}">
      <ul class="langs">
{langs}
      </ul>
    </nav>
  </header>

  <main>
  <section class="hero">
    <img src="{up}assets/icon-640.jpg" width="640" height="640" alt="Dive Phone">
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <p class="soon"><a href="https://apps.apple.com/app/id6853574512">{t["store"]}</a></p>
  </section>

  <section>
    <h2>{t["feat"]}</h2>
    <ul class="features">
{feats}
    </ul>
  </section>

{guides}  <section class="card">
    <h2>{t["priv_h"]}</h2>
    <p>{t["priv"]}</p>
    <p><a href="{up}privacy/">{t["privacy"]}</a></p>
  </section>

  <section>
    <p>{t["req"]}</p>
    <p class="muted small">{t["note"]}</p>
  </section>

  <section class="card">
    <h2>{t["sister"]}</h2>
    <p><a href="https://underblue.enheart.me/{p["dir"]}">UnderBlue</a> — {t["ub"]} · <a href="https://apps.apple.com/app/id6815881625">App Store</a></p>
    <p><a href="https://bubbly.enheart.me/">Bubbly Dive Logbook</a> — {t["bb"]} · <a href="https://apps.apple.com/app/id6813368660">App Store</a></p>
  </section>
  </main>

  <footer>
    <p><a href="{up}support/">{t["support"]}</a> · <a href="{up}privacy/">{t["privacy"]}</a></p>
    <p class="muted small">© 2026 Enheart</p>
  </footer>
</body>
</html>
"""


for lang, page in PAGES.items():
    out = ROOT / page["dir"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(lang, page), encoding="utf-8")

paths = [p["dir"] for p in PAGES.values()] + ["support/", "privacy/"] + sitemap_paths()
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in paths) + "</urlset>\n", encoding="utf-8")
