# Данные и визуал профиля / Profile visuals

Оригинальные SVG-карточки из публичных данных GitHub. Все доли языков рассчитаны по байтам исходного кода публичных non-fork репозиториев владельца. Текущая и рекордная серии относятся к последним 365 дням; незавершённый нулевой день не обрывает вчерашнюю серию. Календарь содержит точное публично видимое число вкладов на каждую дату. Анимации надписи и змейки используют CSS внутри SVG, без JavaScript, GIF и стороннего сервиса генерации.

Генератор проверяет все 365 календарных дат, значения и полноту результата. GitHub Actions обновляет SVG-артефакты на Pages ежедневно; при сбое не публикуются неполные данные. Обновления не создают искусственных коммитов и не влияют на вклад.

```bash
python scripts/update_profile.py
# Для воспроизведения из существующего снимка:
python scripts/update_profile.py --snapshot profile/snapshot.json
```

Переменная окружения `GITHUB_TOKEN` необязательна локально, в CI используется встроенный read-only токен для публичных данных.

Public GitHub data only; languages are measured by code bytes in public non-fork repositories, streaks cover the trailing 365 days. The calendar animates via CSS inside SVG. The scheduled deployment refreshes assets without creating contribution-inflating commits. Failed refreshes leave the previous working deployment intact.

Technology icons are sourced from [Simple Icons](https://github.com/simple-icons/simple-icons) ([CC0 license](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md)); brand marks belong to their respective owners.

### Карта проектов

`scripts/generate_project_tree.py` строит `project-tree-ru.svg` и `project-tree-en.svg` из фактической вложенности разделов и ссылок в обеих версиях README. GitHub Pages обновляет карту при изменении README; CSS находится внутри SVG, без внешних скриптов. Локальные SVG остаются доступными для просмотра.
