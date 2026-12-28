# Статистика профиля / Profile statistics

Карточки и календарь — оригинальные SVG из публичных данных GitHub, без сторонних счётчиков и без автоматических коммитов, которые могли бы искажать активность.

- Данные профиля: публичные репозитории владельца, число подписчиков, сумма звёзд всех его публичных репозиториев и байты языков публичных non-fork репозиториев. При первоначальном снимке эти агрегаты получены запросом к официальному GraphQL API GitHub; `scripts/update_profile.py` может обновить их через публичный REST API.
- Календарь: точные публично видимые дневные вклады GitHub за последние 365 дней; серия считается по дням с вкладом. Если текущий день ещё не закончился и равен нулю, текущая серия отсчитывается до вчерашнего дня. Рекорд рассчитан в этом же периоде, не за всю жизнь аккаунта.
- Дата снимка указана на карточке. Актуальный публичный график: [профиль GitHub](https://github.com/DarkSwordman999).
- Змейка — анимация реальных ячеек календаря. Она не создаёт вкладов и не меняет статистику.

Обновление вручную, из корня репозитория:

```bash
python scripts/update_profile.py
python -m pip install Pillow
python scripts/render_animations.py
```

При ограничении публичного API можно использовать read-only `GITHUB_TOKEN` как переменную окружения; токен не сохраняется в файлах. По ошибке сбора новый снимок не публикуется. После проверки можно отдельно зафиксировать изменившиеся файлы.

The cards and calendar use only public GitHub data. Language percentages measure code bytes in public non-fork repositories, rather than a count of languages or repositories. Streaks cover the trailing 365 days. The assets are dated snapshots, not artificially boosted live counters. Run the above commands to refresh; the snake visualizes the same verified calendar.
