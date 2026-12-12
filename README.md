# Barokat milliy taomlari — sayt

"Barokat" milliy taomlari (Sirdaryo) uchun bir sahifali sayt: o'zbek, rus va ingliz tillarida.

Jonli sayt: https://barokat-milliy-taomlari.netlify.app

## Tuzilishi

| Fayl | Vazifasi |
|---|---|
| `src/index.html` | O'zbekcha asl sahifa (shablon). Dizayn va matn shu yerda. |
| `i18n.py` | Ruscha va inglizcha tarjimalar hamda to'liq menyu (3 tilda, narxlar bilan). |
| `build.py` | Shablon + tarjimalardan `dist/` ga uch sahifa yig'adi. |
| `public/img/hd/` | Rasmlar. |

## Yig'ish

```
python build.py
```

Natija: `dist/index.html` (uz), `dist/ru/index.html`, `dist/en/index.html`.

## Matnni o'zgartirish

1. `src/index.html` dagi o'zbekcha matnni o'zgartiring.
2. `i18n.py` dagi `T` ro'yxatida o'sha qatorning birinchi ustunini ham xuddi shunday yangilang, ruscha va inglizcha tarjimasini yozing.
3. `python build.py` ni ishga tushiring. Agar biror o'zbekcha matn shablonda topilmasa, skript qaysi qatorligini aytib to'xtaydi.

Menyuni o'zgartirish uchun faqat `i18n.py` dagi `MENU` ni tahrirlang.

## Deploy

`netlify.toml` Netlify'ga `python3 build.py` ni ishga tushirib, `dist/` ni chiqarishni aytadi.
