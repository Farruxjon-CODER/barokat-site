# -*- coding: utf-8 -*-
"""src/index.html (o'zbekcha shablon) + i18n.py -> dist/ (uz, ru, en).

Ishga tushirish:  python build.py
Natija:  dist/index.html (uz), dist/ru/index.html, dist/en/index.html, dist/img/...
"""
import json
import pathlib
import shutil
import sys

from i18n import MENU, SITE, T

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src" / "index.html"
PUBLIC = ROOT / "public"
DIST = ROOT / "dist"

LANGS = [("uz", "", "UZ"), ("ru", "ru/", "RU"), ("en", "en/", "EN")]
IDX = {"uz": 0, "ru": 1, "en": 2}
ON = ' class="on" aria-current="true"'


def menu_js(lang):
    out = []
    for cat, items in MENU:
        rows = []
        for name, price, desc in items:
            row = [name[lang], price]
            if desc:
                row.append(desc[lang])
            rows.append(row)
        out.append({"cat": cat[lang], "items": rows})
    return json.dumps(out, ensure_ascii=False, indent=1)


def build(lang, path):
    html = SRC.read_text(encoding="utf-8")
    if lang != "uz":
        col = IDX[lang]
        for row in T:
            uz = row[0]
            if uz not in html:
                sys.exit(f"[{lang}] shablonda topilmadi: {uz[:70]!r}")
            html = html.replace(uz, row[col])

    up = "../" if path else ""
    # rasmlar va logotip subpapkalardan ham ochilsin
    html = html.replace('src="img/', f'src="{up}img/').replace('href="img/', f'href="{up}img/')

    hreflang = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE}{p}">' for code, p, _ in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    switch = '<nav class="langs" aria-label="Til / Язык / Language">' + "".join(
        f'<a href="{up}{p or "./"}" hreflang="{code}" lang="{code}"{ON if code == lang else ""}>{label}</a>'
        for code, p, label in LANGS
    ) + "</nav>"

    html = (html.replace("%%HREFLANG%%", hreflang)
                .replace("%%LANGS%%", switch)
                .replace("%%MENU%%", menu_js(lang)))
    if "%%" in html:
        sys.exit(f"[{lang}] to'ldirilmagan belgi qoldi")

    out = DIST / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="\n")
    print(f"ok  {out.relative_to(ROOT)}")


if __name__ == "__main__":
    # papkaning o'zini emas, ichini tozalaymiz (lokal server ochiq bo'lsa ham ishlaydi)
    DIST.mkdir(exist_ok=True)
    for item in DIST.iterdir():
        shutil.rmtree(item) if item.is_dir() else item.unlink()
    shutil.copytree(PUBLIC, DIST, dirs_exist_ok=True)
    for code, p, _ in LANGS:
        build(code, p)
