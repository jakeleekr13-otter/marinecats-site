#!/usr/bin/env python3
"""Build the guide pages (English and Korean). Run: python3 _build/build_guides.py

Edit the text in GUIDES, then run this again. build_landing.py adds the guide URLs to sitemap.xml.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://marinecats.enheart.me/"
UB = "https://underblue.enheart.me/"
UPDATED = "2026-12-29"
APPS = {  # key -> (App Store URL, website URL for a language)
    "ub": ("https://apps.apple.com/app/id6815881625", lambda L: UB + L["dir"]),
    "bb": ("https://apps.apple.com/app/id6813368660", lambda L: "https://bubbly.enheart.me/"),
}

LANGS = {
    "en": dict(dir="", label="English", nav="Language", guides="Guides", index_title="Dive housing guides for iPhone",
               index_lead="How to set up an iPhone in a dive housing: leak checks, screen and battery, and macro.",
               related="Related guides", app_h="About Dive Phone",
               app="Dive Phone is a camera app for iPhone inside a dive housing, made for SeaFrogs SF-PH-08, SF-PH-01 Pro and SF-PH-02 housings. It needs iOS 26 or later and is available on the App Store. It is an independent app and is not affiliated with SeaFrogs.",
               ub_h="After the dive: our other apps", store="App Store", site="Website",
               ub="UnderBlue corrects the color of underwater photos and videos. From a Dive Phone dive album you can share a photo or a video to it.",
               bb="Bubbly Dive Logbook is a logbook for scuba divers and freedivers. It can show the photos and videos from your dive day next to the log.",
               support="Support", privacy="Privacy Policy"),
    "ko": dict(dir="ko/", label="한국어", nav="언어", guides="가이드", index_title="아이폰 다이빙 하우징 가이드",
               index_lead="다이빙 하우징에 아이폰을 넣을 때 필요한 누수 점검, 화면과 배터리, 접사 설정을 정리했습니다.",
               related="함께 읽기", app_h="Dive Phone 소개",
               app="Dive Phone은 다이빙 하우징에 넣은 iPhone을 위한 카메라 앱으로, SeaFrogs SF-PH-08, SF-PH-01 Pro, SF-PH-02 하우징에 맞춰 만들었습니다. iOS 26 이상이 필요하며 App Store에서 받을 수 있습니다. 독립적으로 만든 앱이고 SeaFrogs와 제휴 관계가 없습니다.",
               ub_h="다이빙을 마친 뒤: 함께 쓰는 앱", store="App Store", site="웹사이트",
               ub="UnderBlue는 수중 사진과 영상의 색을 보정하는 앱입니다. Dive Phone 다이브 앨범에서 사진이나 영상을 바로 공유할 수 있습니다.",
               bb="Bubbly Dive Logbook은 스쿠버·프리다이버를 위한 로그북 앱입니다. 다이빙한 날의 사진과 영상을 로그 옆에서 볼 수 있습니다.",
               support="지원", privacy="개인정보 처리방침"),
}

# Each section is (heading, blocks). A block is a paragraph (str), ("ul", [...]) or ("ol", [...]).
GUIDES = {
    "dive-housing-vacuum-leak-test": {
        "ub": "guides/smartphone-underwater-housing/",
        "en": dict(
            title="How to vacuum leak-test an iPhone dive housing",
            desc="Check an iPhone dive housing before you get in: inspect the O-ring, pump out some air and watch whether the pressure holds.",
            lead="If your housing has a vacuum valve and pump, your iPhone's barometer can show whether the pressure inside holds. A pass does not promise the housing is watertight, so keep doing your maker's checks too.",
            sections=[
                ("Why a vacuum test works", ["When you pump some air out, the pressure inside the housing is lower than outside. If there is a gap, air gets back in and the pressure rises again. The iPhone is inside the housing, so its barometer can read that change."]),
                ("Before you start", [("ul", [
                    "Look for hair, sand or lint on the O-ring and in its groove.",
                    "Make sure your housing has a vacuum valve and pump. If it does not, follow the maker's method.",
                    "Keep the housing in the shade. Air warming in the sun or cooling in water changes the pressure and can upset the result.",
                ])]),
                ("Run the check in Dive Phone", [("ol", [
                    "Open Pre-Dive Checklist and tap Start Vacuum Seal Check.",
                    "Put the iPhone in, close the housing and pump the air out. Stay on the checklist screen. The check stops if you close it or leave the app.",
                    "When the pressure is 8 kPa below the starting value, a 60-second hold test starts by itself.",
                    "If the pressure rises by more than 0.8 kPa during the hold, you get a leak warning. If not, the check passes.",
                ])]),
                ("Reading the result", [
                    "Leak warning: do not dive. Open the housing, clean the O-ring and groove, and test again.",
                    "Pass: no leak was detected during those 60 seconds. The test does not cover pressure at depth, a very slow leak or a leak that starts when you press a button.",
                    "8 kPa, 60 seconds and 0.8 kPa are the values Dive Phone uses. They are not a housing maker's rating. If your maker gives other values, follow the maker.",
                ]),
                ("If your pump has its own gauge or light", ["Follow that indicator and its instructions. In the first few meters, ask your buddy to look for bubbles."]),
            ]),
        "ko": dict(
            title="아이폰 수중 하우징 누수 점검: 입수 전에 진공으로 확인하기",
            desc="아이폰 다이빙 하우징을 입수 전에 점검하는 방법. O링을 살피고, 공기를 조금 뺀 뒤 압력이 유지되는지 확인합니다.",
            lead="진공 밸브와 펌프가 있는 하우징이라면, 아이폰 기압계로 안의 압력이 유지되는지 볼 수 있습니다. 통과해도 방수를 보장하지는 않으니 제조사가 안내하는 점검도 함께 하세요.",
            sections=[
                ("진공으로 확인하는 원리", ["하우징 안의 공기를 조금 빼면 안쪽 압력이 바깥보다 낮아집니다. 틈이 있으면 공기가 들어와 압력이 다시 올라갑니다. 아이폰이 하우징 안에 있으니 아이폰 기압계로 그 변화를 읽을 수 있습니다."]),
                ("시작하기 전에", [("ul", [
                    "O링과 홈에 머리카락, 모래, 섬유가 없는지 살핍니다.",
                    "진공 밸브와 펌프가 있는 하우징인지 확인합니다. 없다면 제조사가 안내하는 방법을 따릅니다.",
                    "하우징을 그늘에 둡니다. 햇볕에 데워지거나 물에 식으면 압력이 바뀌어 결과가 흔들릴 수 있습니다.",
                ])]),
                ("Dive Phone으로 점검하는 순서", [("ol", [
                    "'입수 전 체크리스트'를 열고 '진공 씰 체크 시작'을 누릅니다.",
                    "아이폰을 넣고 하우징을 닫은 뒤 펌프로 공기를 뺍니다. 체크리스트 화면은 그대로 둡니다. 화면을 닫거나 앱을 벗어나면 점검이 멈춥니다.",
                    "압력이 시작값보다 8 kPa 낮아지면 60초 유지 시험이 자동으로 시작됩니다.",
                    "60초 동안 압력이 0.8 kPa보다 많이 오르면 누수 경고가 뜨고, 그렇지 않으면 통과합니다.",
                ])]),
                ("결과 읽는 법", [
                    "누수 경고가 뜨면 들어가지 마세요. 하우징을 열고 O링과 홈을 닦은 뒤 다시 점검합니다.",
                    "통과는 그 60초 동안 새는 것이 감지되지 않았다는 뜻입니다. 수심의 압력, 아주 느린 누수, 버튼을 누를 때 생기는 누수까지 확인한 것은 아닙니다.",
                    "8 kPa, 60초, 0.8 kPa는 Dive Phone이 쓰는 기준이며 하우징 제조사의 규격이 아닙니다. 제조사가 다른 수치를 안내하면 제조사를 따르세요.",
                ]),
                ("펌프에 게이지나 표시등이 있다면", ["그 표시와 설명서를 따르세요. 입수 직후 몇 미터에서는 버디에게 기포가 나오는지 봐 달라고 하세요."]),
            ]),
    },
    "iphone-dive-housing-screen-heat-battery": {
        "ub": "guides/underwater-video-tips/",
        "en": dict(
            title="iPhone in a dive housing: screen lock, heat and battery",
            desc="Settings to make on land so your iPhone does not lock, overheat or run out of space inside a dive housing.",
            lead="Inside many housings you cannot touch the screen. Sort out auto-lock, alerts, battery and storage before you close the case.",
            sections=[
                ("Set up the iPhone on land", [("ul", [
                    "Turn on Do Not Disturb or Airplane Mode. If your housing uses Bluetooth buttons, check that Bluetooth is still on.",
                    "Using the built-in Camera app: set Settings > Display & Brightness > Auto-Lock to Never, and set it back after the trip.",
                    "Guided Access (Settings > Accessibility) keeps the iPhone on one app. Triple-click the side button to start it. If your buttons send volume signals, leave Volume Buttons on in its options.",
                    "Free up storage and charge the battery. 4K 60 fps video fills space and warms the phone faster than lower settings.",
                ])]),
                ("Screen and battery in Dive Phone", [
                    "While you are in dive mode, Dive Phone stops the iPhone from auto-locking and dims the screen in steps instead. With the default settings:",
                    ("ul", [
                        "After about 20 seconds the screen dims. Pressing the shutter wakes it and takes the shot.",
                        "After about 60 seconds the screen goes black. Pressing the shutter wakes it and takes the shot. Other buttons only wake it.",
                        "After about 3 minutes the camera turns off until the next press.",
                        "While recording, the screen dims but does not go black.",
                    ]),
                ]),
                ("Heat and storage", [
                    "Keep the phone and housing out of direct sun before the dive.",
                    ("ul", [
                        "When the iPhone reports serious heat, Dive Phone turns off preview assists, limits the torch and records the next clip at 30 fps (on by default).",
                        "At critical heat it saves the current recording and pauses the camera to cool down.",
                        "With less than 1.5 GB free it does not start a new video.",
                    ]),
                ]),
            ]),
        "ko": dict(
            title="다이빙 하우징 속 아이폰: 화면 잠김, 발열, 배터리 대비",
            desc="아이폰이 다이빙 하우징 안에서 잠기거나 과열되거나 저장 공간이 모자라지 않도록 땅에서 끝낼 설정입니다.",
            lead="하우징에 넣고 나면 화면을 만질 수 없는 경우가 많습니다. 자동 잠금, 알림, 배터리, 저장 공간은 닫기 전에 정리하세요.",
            sections=[
                ("땅에서 할 아이폰 설정", [("ul", [
                    "방해금지 모드나 에어플레인 모드를 켭니다. 블루투스 버튼을 쓰는 하우징이라면 블루투스가 켜져 있는지 확인합니다.",
                    "기본 카메라 앱을 쓴다면 설정 > 디스플레이 및 밝기 > 자동 잠금을 '안 함'으로 바꾸고, 여행이 끝나면 되돌립니다.",
                    "사용법 유도(설정 > 손쉬운 사용)를 켜면 아이폰이 한 앱에 고정됩니다. 측면 버튼을 세 번 눌러 시작합니다. 하우징 버튼이 음량 신호를 쓴다면 옵션에서 음량 버튼을 켜 둡니다.",
                    "저장 공간을 비우고 배터리를 채웁니다. 4K 60fps 영상은 낮은 설정보다 공간을 빨리 채우고 발열도 큽니다.",
                ])]),
                ("Dive Phone의 화면과 배터리 관리", [
                    "다이브 모드에서 Dive Phone은 아이폰이 자동으로 잠기지 않게 하고, 대신 화면을 단계적으로 어둡게 합니다. 기본 설정은 이렇습니다.",
                    ("ul", [
                        "20초쯤 지나면 화면이 어두워집니다. 이때 셔터를 누르면 화면이 밝아지면서 바로 찍힙니다.",
                        "60초쯤 지나면 검은 화면이 됩니다. 셔터를 누르면 화면이 깨어나면서 찍히고, 다른 버튼은 화면만 켭니다.",
                        "3분쯤 지나면 다음에 누를 때까지 카메라를 끕니다.",
                        "녹화 중에는 화면이 어두워지기만 하고 검게 꺼지지는 않습니다.",
                    ]),
                ]),
                ("발열과 저장 공간", [
                    "입수 전에는 아이폰과 하우징을 직사광선에 두지 마세요.",
                    ("ul", [
                        "아이폰이 '심각' 발열을 알리면 Dive Phone은 미리보기 보조 기능을 끄고 토치를 낮추며, 다음 영상은 30fps로 녹화합니다(기본 켜짐).",
                        "'위험' 발열이면 녹화 중인 영상을 저장하고 식을 때까지 카메라를 멈춥니다.",
                        "남은 공간이 1.5GB보다 적으면 새 영상 녹화를 시작하지 않습니다.",
                    ]),
                ]),
            ]),
    },
    "iphone-underwater-macro-lens-lock": {
        "ub": "guides/fix-blue-green-underwater-photos/",
        "en": dict(
            title="iPhone underwater macro: stop the lens from switching",
            desc="Why an iPhone changes lenses when you get close, and how to keep it on one lens behind a wet macro lens.",
            lead="When you move in close, iPhones with automatic macro switch to the ultra wide camera. With a wet macro lens on your housing port, the other camera may not look through it, and focus and framing change.",
            sections=[
                ("In the built-in Camera app", ["On models with automatic macro, turn on Settings > Camera > Macro Control. A flower button then appears in the Camera app and lets you turn the automatic switch off. To keep your choice, turn on Macro Control under Preserve Settings. Do this on land. Names can differ by model and iOS version."]),
                ("Lens lock in Dive Phone", [
                    "Wet Lens Lock blocks automatic switching and keeps zoom between 1x and 2x, so the camera does not jump to the ultra wide or a long telephoto.",
                    ("ul", [
                        "Turn it on from the LENS item in the quick menu, or pick the P2 Macro preset.",
                        "P2 Macro also sets macro focus, ProRAW 48 MP on iPhones that support it, and white balance for a video light (5400K). Use it when you shoot with a light.",
                    ]),
                ]),
                ("Shooting tips", [("ul", [
                    "Check for bubbles between the port and the wet lens after you get in.",
                    "A wet macro lens focuses in a narrow range. Move the whole camera slowly in and out and take several shots.",
                ])]),
                ("Send your shots to UnderBlue", ["From a Dive Phone dive album you can share a photo or a video to UnderBlue, our color correction app. Sharing several photos at once, up to 10, is for correcting in a batch, which needs UnderBlue Pro."]),
            ]),
        "ko": dict(
            title="아이폰 수중 접사: 렌즈가 멋대로 바뀌지 않게 하기",
            desc="가까이 다가가면 아이폰이 렌즈를 바꾸는 이유와, 습식 접사 렌즈 뒤의 렌즈 하나로 고정하는 방법입니다.",
            lead="자동 매크로가 있는 아이폰은 가까이 다가가면 초광각 카메라로 바꿉니다. 하우징 앞에 습식 접사 렌즈를 달았다면 바뀐 카메라는 그 렌즈를 제대로 통과하지 않을 수 있고, 초점과 구도가 달라집니다.",
            sections=[
                ("기본 카메라 앱에서", ["자동 매크로가 있는 모델은 설정 > 카메라 > '매크로 제어'를 켭니다. 그러면 카메라 앱에 꽃 모양 버튼이 나타나 자동 전환을 끌 수 있습니다. 끈 상태를 유지하려면 '설정 유지'에서 매크로 제어를 켭니다. 땅에서 미리 해 두세요. 모델과 iOS 버전에 따라 이름이 다를 수 있습니다."]),
                ("Dive Phone의 습식 렌즈 고정", [
                    "습식 렌즈 고정은 자동 전환을 막고 줌을 1x에서 2x 사이로 제한합니다. 초광각이나 긴 망원으로 갑자기 넘어가지 않습니다.",
                    ("ul", [
                        "퀵 메뉴의 '렌즈' 항목에서 켜거나, P2 접사 프리셋을 고릅니다.",
                        "P2 접사 프리셋은 접사 초점, 지원 기종의 48MP ProRAW, 비디오 라이트용 화이트 밸런스(5400K)도 함께 맞춥니다. 라이트를 켜고 찍을 때 쓰세요.",
                    ]),
                ]),
                ("촬영 팁", [("ul", [
                    "입수한 뒤 포트와 습식 렌즈 사이에 기포가 없는지 확인합니다.",
                    "습식 접사 렌즈는 초점이 맞는 거리가 좁습니다. 카메라 전체를 천천히 앞뒤로 움직이며 여러 장 찍습니다.",
                ])]),
                ("UnderBlue로 색 보정하기", ["Dive Phone 다이브 앨범에서 원본 사진이나 영상을 색 보정 앱 UnderBlue로 공유할 수 있습니다. 여러 장(최대 10장)을 한 번에 보정하려면 UnderBlue Pro가 필요합니다."]),
            ]),
    },
}


def block(b):
    if isinstance(b, str):
        return f"    <p>{escape(b)}</p>"
    tag, items = b
    lis = "\n".join(f"      <li>{escape(i)}</li>" for i in items)
    return f"    <{tag}>\n{lis}\n    </{tag}>"


def page(lang, path, title, desc, body):
    """path is the page path without the language folder, for example 'guides/'."""
    L = LANGS[lang]
    rel = L["dir"] + path
    up = "../" * rel.count("/")
    url = SITE + rel
    alts = "\n".join(f'  <link rel="alternate" hreflang="{c}" href="{SITE}{l["dir"]}{path}">' for c, l in LANGS.items())
    langs = "\n".join(
        f'      <li><a href="{up}{l["dir"]}{path}" hreflang="{c}" lang="{c}"'
        f'{" aria-current=" + chr(34) + "page" + chr(34) if c == lang else ""}>{l["label"]}</a></li>'
        for c, l in LANGS.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Dive Phone</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="canonical" href="{url}">
{alts}
  <link rel="alternate" hreflang="x-default" href="{SITE}{path}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Dive Phone">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/icon-640.jpg">
  <link rel="icon" type="image/png" href="{up}assets/favicon.png">
  <link rel="stylesheet" href="{up}landing.css">
</head>
<body>
  <header class="top">
    <a class="brand" href="{up}{L["dir"] or "./"}"><img src="{up}assets/apple-touch-icon.png" width="36" height="36" alt="">Dive Phone</a>
    <nav aria-label="{L["nav"]}">
      <ul class="langs">
{langs}
      </ul>
    </nav>
  </header>

  <main>
{body.replace("{up}", up)}
  </main>

  <footer>
    <p><a href="{up}{L["dir"]}guides/">{L["guides"]}</a> · <a href="{up}support/">{L["support"]}</a> · <a href="{up}privacy/">{L["privacy"]}</a></p>
    <p class="muted small">© 2026 Enheart</p>
  </footer>
</body>
</html>
"""


def write(rel, html):
    out = ROOT / rel / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def build():
    for lang, L in LANGS.items():
        cards = "\n".join(
            f'    <li><a href="{slug}/">{escape(g[lang]["title"])}</a><br><span class="muted">{escape(g[lang]["desc"])}</span></li>'
            for slug, g in GUIDES.items())
        index = f'  <section>\n    <h1>{L["index_title"]}</h1>\n    <p class="lead">{L["index_lead"]}</p>\n    <ul>\n{cards}\n    </ul>\n  </section>'
        write(L["dir"] + "guides/", page(lang, "guides/", L["index_title"], L["index_lead"], index))

        for slug, g in GUIDES.items():
            t = g[lang]
            parts = [f'  <article>\n    <h1>{escape(t["title"])}</h1>\n    <p class="muted small">{UPDATED}</p>\n    <p class="lead">{escape(t["lead"])}</p>']
            for heading, blocks in t["sections"]:
                parts.append(f"    <h2>{escape(heading)}</h2>\n" + "\n".join(block(b) for b in blocks))
            parts.append("  </article>")
            ub_link = UB + L["dir"] + g["ub"]
            ub_text = {"en": "Read UnderBlue's underwater photo guide.",
                       "ko": "UnderBlue의 수중 촬영 가이드도 읽어 보세요."}[lang]
            related = "\n".join(
                f'      <li><a href="../{s}/">{escape(o[lang]["title"])}</a></li>' for s, o in GUIDES.items() if s != slug)
            parts.append(f'  <section class="card">\n    <h2>{L["app_h"]}</h2>\n    <p>{escape(L["app"])}</p>\n    <p><a href="https://apps.apple.com/app/id6853574512">{L["store"]}</a></p>\n  </section>')
            apps = "\n".join(
                f'    <p>{escape(L[key])} <a href="{APPS[key][0]}">{L["store"]}</a> · <a href="{APPS[key][1](L)}">{L["site"]}</a></p>'
                for key in ("ub", "bb"))
            parts.append(f'  <section>\n    <h2>{L["ub_h"]}</h2>\n{apps}\n    <p><a href="{ub_link}">{ub_text}</a></p>\n  </section>')
            parts.append(f'  <section>\n    <h2>{L["related"]}</h2>\n    <ul>\n{related}\n    </ul>\n  </section>')
            write(L["dir"] + f"guides/{slug}/", page(lang, f"guides/{slug}/", t["title"], t["desc"], "\n".join(parts)))


def sitemap_paths():
    return [l["dir"] + p for l in LANGS.values() for p in ["guides/"] + [f"guides/{s}/" for s in GUIDES]]


if __name__ == "__main__":
    build()
