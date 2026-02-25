# Jump Playable Ad

Краткий проект интерактивного playable-баннера на `PixiJS` + `GSAP`.

## Структура

- `index.html` — основная версия проекта с внешними ассетами.
- `build.py` — скрипт сборки в single-file формат.
- `index_single_file.html` — собранный единый HTML (встроенные ассеты).
- `build_html.zip` — ZIP-архив с `index_single_file.html`.
- `bottle_assets/` — изображения, спрайты, JSON-анимации и аудио.

## Запуск локально

Из корня проекта:

```bash
python3 -m http.server 8080
```

После этого откройте в браузере:

- `http://localhost:8080/index.html` (обычная версия)
- `http://localhost:8080/index_single_file.html` (single-file версия)

## Сборка

```bash
python3 build.py
```

Скрипт генерирует/обновляет:

- `index_single_file.html`

Для упаковки single-file версии в ZIP:

```bash
zip -j -FS build_html.zip index_single_file.html
```

## Примечания

- Проект ориентирован на playable-формат с CTA-кнопкой.
- Для итоговой раздачи обычно используется `index_single_file.html` и ZIP-архив с ним.
