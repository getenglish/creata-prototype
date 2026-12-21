# Креата 2.0: прототип кабинета креатора

Кликабельный прототип нового кабинета creata.gg. Живая версия: https://creata-prototype.vercel.app

## Что где

- `index.html`: исходник прототипа, весь интерфейс в одном файле (HTML, CSS, JS).
- `data.js`: данные форматов (названия, ставки, обложки).
- `dist/`: то, что выложено на Vercel. `dist/index.html` = `index.html`, в который встроен `data.js`.
  - `dist/img/`: обложки форматов, `dist/img/av/`: фото-аватарки участников (Unsplash, список в `AVATARS-unsplash.txt`).
  - `dist/tut/`: видео курса новичка, `dist/fonts/`: Days One и Geist, `dist/shots/`: скриншоты для страницы в Kernel.
- `docs/ux-research-2026-12-21.md`: исследование удобства и сравнение с крупными приложениями.

## Выложить

```bash
cd dist && npx vercel deploy --prod --yes
```

Все имена, суммы и сообщения в прототипе вымышленные (пример данных креатора).

## Логотипы

- `dist/img/pay/kaspi.png`: значок Kaspi с kaspi.kz (favicon 192px), только чтобы показать способ выплаты в прототипе.
