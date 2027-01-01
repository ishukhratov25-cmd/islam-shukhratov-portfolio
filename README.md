# Ислам Шухратов — портфолио

Сайт графического и моушн-дизайнера. Публикуется через GitHub Pages из ветки `main`.

## Как устроено

- `src/index.html` — единственный исходник: вся вёрстка, стили, скрипт и тексты на трёх языках (объект `T`).
- `build.py` — собирает из него публичные страницы: `index.html` (RU), `uz/index.html`, `en/index.html`,
  а также `sitemap.xml` и `robots.txt`. В каждой странице свои title, description, canonical, hreflang и Open Graph.
- `projects.py` — страницы проектов (`badges/`, `business-cards/`, `iman-chocolate/`, `club-flags/`, `envelope/`, `bank-card/`) на трёх языках: тексты и порядок картинок.
  Стили — `project.css`, картинки — `img/`, шрифт заголовков Alegreya (SIL OFL) — `fonts/`.
- `og.png` — превью для ссылок в мессенджерах, `favicon.svg` — значок вкладки.

## Как править

1. Меняйте только `src/index.html` (или тексты в `build.py` для описаний в поиске).
2. Запустите `python3 build.py`.
3. Закоммитьте всё, включая собранные файлы, и отправьте в `main` — GitHub Pages обновит сайт примерно за минуту.

## Свой домен

Поменяйте `SITE` в `build.py`, создайте файл `CNAME` с доменом (например `shukhratov.com`), пересоберите и закоммитьте.
