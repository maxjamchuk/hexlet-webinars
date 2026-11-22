# Воркшоп SQL: аналитика на SQL

Цель: собрать небольшой аналитический отчёт и проверить, **что именно он считает**: строки или персонажей, известные значения или пропуски, числитель и знаменатель доли. На примере каталога персонажей разбираем агрегаты, `GROUP BY`, `HAVING`, `JOIN`, условный подсчёт, CTE и оконные функции.

Аудитория — студенты разных направлений программирования. Предполагается знакомство с `SELECT`, `WHERE` и основами `JOIN`; первые минуты содержат повторение. Знание Python не нужно. Преподаватель открывает готовые SQL-файлы и запускает их.

## Быстрый старт

В каталоге уже лежит готовая база `superheroes.sqlite`; пересобирать или скачивать данные не нужно. Потребуется SQLite CLI с поддержкой оконных функций — версия **3.25.0 или новее**. Проверка версии и первый запуск после перехода в `sql_analytics`:

```sh
sqlite3 --version
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/00_preview.sql"
```

`-readonly` также предотвращает создание пустого файла при опечатке в имени базы. На Windows, если `sqlite3` не добавлен в `PATH`, запустите `sqlite3.exe` из его каталога через `.\sqlite3.exe` и укажите полный путь к базе и SQL-файлу либо добавьте каталог программы в `PATH`. [Официальная страница загрузки SQLite](https://www.sqlite.org/download.html).

Python 3.11+ со стандартной библиотекой нужен только автору для [служебной проверки](checks/check_examples.py). Участникам не нужны Python, pip, Docker и сервер БД.

## Данные и связи

| Таблица | Строк | Назначение |
|---|---:|---|
| `publishers` | 4 | Справочник издательств |
| `teams` | 8 | Команды; `heroes.team_id` может быть `NULL` |
| `heroes` | 412 | Одна строка — один персонаж; `publisher_id` ссылается на `publishers.id` |
| `powers` | 36 | Справочник способностей |
| `hero_powers` | 1047 | Связи `heroes.id` → `hero_powers.hero_id` → `powers.id` |
| `sources` | 416 | Записи о происхождении данных |

Подробности о фиксированной копии и её ограничениях — в [DATA_SOURCE.md](DATA_SOURCE.md). Каталог учебный и неполный. `power_level` и `is_active` — искусственные поля. `NULL` в `team_id` означает отсутствие сведений о команде, а отсутствие строки в `hero_powers` — отсутствие **записанной** связи со способностью. Год первого появления персонажа не является временным рядом активности. Имена и значения не исправляются по канону.

## Карта примеров

Каждый файл содержит один самостоятельный читающий запрос. В столбце «Строка» указан смысл одной строки **результата**.

| № | Файл | Вопрос | Новая идея | Строка | Маршрут |
|---|---|---|---|---|---|
| 00 | [preview](queries/00_preview.sql) | Что в основной таблице? | `SELECT`, `ORDER BY`, `LIMIT` | Персонаж | Основной |
| 01 | [aggregates](queries/01_aggregates.sql) | Сколько строк и пропусков? | `COUNT`, `AVG`, `NULL` | Весь каталог | Основной |
| 02 | [group_by](queries/02_group_by.sql) | Как сравнить издательства? | `JOIN`, `GROUP BY` | Издательство | Основной |
| 03 | [where_having](queries/03_where_having.sql) | Где ≥10 злодеев? | `WHERE` и `HAVING` | Отобранное издательство | Основной |
| 04 | [join_trap](queries/04_join_trap.sql) | Почему стало 1118 строк? | Кратность `LEFT JOIN` | Сравнение трёх счётчиков | Основной |
| 05 | [case_shares](queries/05_case_shares.sql) | Какова доля злодеев? | `CASE`, вещественное деление | Издательство | Основной |
| 06 | [cte_report](queries/06_cte_report.sql) | Как не исказить число героев? | Предварительная агрегация, CTE | Издательство | Основной |
| 07 | [window_average](queries/07_window_average.sql) | Как показать среднее рядом с героем? | `AVG() OVER` | Персонаж | Расширенный |
| 08 | [top_per_publisher](queries/08_top_per_publisher.sql) | Как взять по три из каждого издательства? | `ROW_NUMBER`, `PARTITION BY` | Персонаж из тройки | Расширенный |
| 09 | [ties](queries/09_ties.sql) | Что делать с одинаковыми местами? | `RANK`, `DENSE_RANK` | Вымышленная запись | Резерв |

## Запуск отдельных файлов

Из каталога `sql_analytics`:

```sh
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/00_preview.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/01_aggregates.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/02_group_by.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/03_where_having.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/04_join_trap.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/05_case_shares.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/06_cte_report.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/07_window_average.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/08_top_per_publisher.sql"
sqlite3 -readonly -header -column superheroes.sqlite ".read queries/09_ties.sql"
```

Пример запуска [решения](solutions/01_counts.sql):

```sh
sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/01_counts.sql"
```

Команды подходят для bash и PowerShell при наличии `sqlite3` в `PATH`. Сам SQL не содержит команд оболочки SQLite.

Интерактивно:

```sh
sqlite3 -readonly superheroes.sqlite
```

```text
.headers on
.mode column
.tables
.schema heroes
.read queries/04_join_trap.sql
.quit
```

В графическом клиенте откройте готовую базу, затем нужный SQL-файл и выполните его целиком. Если клиент использует встроенный SQLite, проверьте версию запросом `SELECT sqlite_version();`.

## Маршруты занятия

| Блок | Пример | Минуты |
|---|---|---:|
| Задача, таблицы, повторение `SELECT` | 00 | 8 |
| Агрегаты, `NULL`, `GROUP BY` | 01–02 | 15 |
| `WHERE` и `HAVING` | 03 | 12 |
| `JOIN` и ошибки подсчёта | 04 | 20 |
| `CASE` и доли | 05 | 12 |
| CTE и итоговый отчёт | 06 | 15 |
| Итоги и вопросы | — | 8 |
| **Основной маршрут** | **00–06** | **90** |

Расширенный маршрут **110 минут**: перед итогами добавить 20 минут на 07–08. Резерв до **120 минут**: ещё 10 минут на 09 и обсуждение равенств. Если группа движется медленнее, исключите 07–09; разбор `NULL`, знаменателя доли и размножения строк остаётся в основном маршруте. [Шесть коротких заданий](exercises.md) по 1–3 минуты входят в минуты соответствующих блоков. [Решения](solutions/) и [фактические результаты](expected_results.md) доступны отдельно.

За рамками: CRUD и DDL как отдельные темы, индексы и `EXPLAIN`, рекурсивные CTE, оконные рамки, `LAG`/`LEAD`, временные ряды, retention, воронки, BI, ORM и интеграция с языками.

## Как читать результаты

`COUNT(*)` считает строки, `COUNT(column)` — только значения, отличные от `NULL`. После `LEFT JOIN` строк может стать больше, чем персонажей: 1047 записанных связей плюс 71 персонаж без связи дают 1118 строк. `COUNT(DISTINCT h.id)` полезен для конкретного счётчика персонажей, но не исправляет любое среднее; `INNER JOIN` исключил бы 71 персонажа совсем.

В доле злодеев знаменатель — **все** персонажи издательства в каталоге, включая `alignment='unknown'`. Условие в `WHERE` сократило бы знаменатель. `100.0` обеспечивает вещественное деление; `NULLIF(COUNT(*), 0)` задаёт результат `NULL` для неопределённой доли при нулевом знаменателе. В данном запросе группы непустые, поэтому их `COUNT(*)` не равен нулю. Среднее число записанных способностей включает нулевые записи и характеризует каталог, а не реальные способности.

## Проверка и частые ошибки

Из корня репозитория:

```sh
python sql_analytics/checks/check_examples.py
```

Если команда `python` недоступна, используйте `python3` или `py -3`. Скрипт проверяет SHA-256, целостность, размеры таблиц, опорные результаты и запуск файлов в прямом и обратном порядке в новых read-only соединениях. Пути вычисляются относительно самого скрипта.

| Симптом | Проверка или действие |
|---|---|
| `sqlite3` не найден | Установить SQLite CLI и проверить `PATH` |
| `unable to open database file` | Перейти в `sql_analytics`, проверить имя и наличие `superheroes.sqlite` |
| `no such table: heroes` | Проверить, какой файл базы открыт; не создавать таблицу вручную |
| `near OVER: syntax error` | Проверить фактическую версию движка SQLite: нужна ≥3.25.0 |
| `can't open queries/...` | Проверить рабочий каталог и имя SQL-файла |
| Результаты отличаются | Проверить SHA-256 базы и версии материалов; не пересобирать БД онлайн |

Обычные запросы к этой небольшой базе рассчитаны на практически мгновенный локальный запуск; ориентир — менее секунды на запрос, но это не обещание для любого устройства.

Исходный вебинар: [SQL для разработчиков и DevOps](../sql_for_dev_and_ops/README.md). Справка: [оконные функции SQLite](https://www.sqlite.org/windowfunctions.html), [WITH/CTE](https://www.sqlite.org/lang_with.html).
