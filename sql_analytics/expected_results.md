# Фактические результаты

Все таблицы получены запуском файлов на фиксированной копии `superheroes.sqlite`. Команды выполняются из каталога `sql_analytics`. Числа с завершающим нулём могут отображаться по-разному в разных клиентах SQLite, например `43.5` и `43.50`.

## Примеры

### [00 — просмотр](queries/00_preview.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/00_preview.sql"`

| id | alias | power_level |
|---:|---|---:|
| 1 | Spider-Man | 83 |
| 2 | Iron Man | 83 |
| 3 | Captain America | 83 |
| 4 | Thor | 83 |
| 5 | Hulk | 78 |
| 6 | Black Widow | 78 |
| 7 | Hawkeye | 74 |
| 8 | Wolverine | 78 |

Показаны **только первые восемь** из 412 персонажей по `id`; `LIMIT` не означает, что в таблице всего восемь строк.

### [01 — агрегаты](queries/01_aggregates.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/01_aggregates.sql"`

| heroes_total | years_known | years_missing | min_power | max_power | avg_power |
|---:|---:|---:|---:|---:|---:|
| 412 | 350 | 62 | 19 | 92 | 68.01 |

`COUNT(*)` считает всех персонажей, `COUNT(first_appearance_year)` пропускает `NULL`. Нулём неизвестный год заменять нельзя. `AVG` тоже пропускает `NULL` в своей колонке; здесь `power_level` заполнен у всех 412.

### [02 — издательства](queries/02_group_by.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/02_group_by.sql"`

| publisher | heroes_count | years_known | avg_power |
|---|---:|---:|---:|
| DC Comics | 157 | 149 | 77.72 |
| Marvel Comics | 152 | 148 | 75.91 |
| Dark Horse Comics | 52 | 33 | 43.5 |
| Image Comics | 51 | 20 | 39.59 |

Одна строка — издательство в **этом каталоге**. Присоединение справочника по одному `publisher_id` не размножает персонажей. Число записей не является рыночной долей.

### [03 — WHERE и HAVING](queries/03_where_having.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/03_where_having.sql"`

| publisher | villains_count |
|---|---:|
| DC Comics | 43 |
| Marvel Comics | 35 |

`WHERE` оставляет строки злодеев до группировки, `HAVING` — группы с десятью и более такими строками. Путать два этапа нельзя.

### [04 — ловушка JOIN](queries/04_join_trap.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/04_join_trap.sql"`

| joined_rows | heroes_total | recorded_power_links |
|---:|---:|---:|
| 1118 | 412 | 1047 |

Строка соединения — связь персонажа с **записанной** способностью; для 71 персонажа без связи `LEFT JOIN` оставляет строку с `NULL` справа. Поэтому 1047 + 71 = 1118. `COUNT(hp.power_id)` пропускает эти `NULL`, `COUNT(DISTINCT h.id)` считает персонажей. `DISTINCT` здесь не универсальное исправление агрегатов: `AVG(DISTINCT power_level)` удалил бы одинаковые значения у разных персонажей. С `INNER JOIN` осталось бы 341 персонаж; `DISTINCT` потерянных героев не восстановит.

### [05 — условная доля](queries/05_case_shares.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/05_case_shares.sql"`

| publisher | heroes_count | villains_count | villains_pct |
|---|---:|---:|---:|
| DC Comics | 157 | 43 | 27.4 |
| Marvel Comics | 152 | 35 | 23.0 |
| Dark Horse Comics | 52 | 3 | 5.8 |
| Image Comics | 51 | 3 | 5.9 |

Доля считает злодеев среди **всех** персонажей издательства, включая `unknown`. Условие в `WHERE` оставило бы в знаменателе только злодеев и дало бы 100%. `100.0` включает вещественное деление, а `NULLIF` выражает правило для нулевого знаменателя; здесь группы непустые.

### [06 — итоговый отчёт с CTE](queries/06_cte_report.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/06_cte_report.sql"`

| publisher | heroes_count | recorded_power_links | avg_recorded_powers |
|---|---:|---:|---:|
| DC Comics | 157 | 493 | 3.14 |
| Marvel Comics | 152 | 465 | 3.06 |
| Dark Horse Comics | 52 | 32 | 0.62 |
| Image Comics | 51 | 57 | 1.12 |

CTE сначала создаёт одну строку на персонажа. Сумма `heroes_count` — 412, `recorded_power_links` — 1047. Среднее включает персонажей с нулём записанных связей и описывает полноту каталога, а не реальную силу. `WITH` действует только внутри запроса и само по себе не обещает ускорение.

### [07 — среднее рядом с персонажем](queries/07_window_average.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/07_window_average.sql"`

| id | alias | publisher | power_level | publisher_avg_power |
|---:|---|---|---:|---:|
| 1 | Spider-Man | Marvel Comics | 83 | 75.91 |
| 2 | Iron Man | Marvel Comics | 83 | 75.91 |
| 3 | Captain America | Marvel Comics | 83 | 75.91 |
| 4 | Thor | Marvel Comics | 83 | 75.91 |
| 5 | Hulk | Marvel Comics | 78 | 75.91 |
| 6 | Black Widow | Marvel Comics | 78 | 75.91 |
| 7 | Hawkeye | Marvel Comics | 74 | 75.91 |
| 8 | Wolverine | Marvel Comics | 78 | 75.91 |

Показаны **только первые восемь** из 412 строк. Среднее `75.91` рассчитано по всем 152 персонажам Marvel, а `LIMIT` сокращает лишь вывод. Окно сохраняет строки персонажей; `GROUP BY` в примере 02 даёт четыре строки.

### [08 — по три на издательство](queries/08_top_per_publisher.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/08_top_per_publisher.sql"`

| alias | publisher | power_level | position |
|---|---|---:|---:|
| Captain Marvel | DC Comics | 92 | 1 |
| Etrigan the Demon | DC Comics | 92 | 2 |
| Doctor Manhattan | DC Comics | 92 | 3 |
| Ash Williams | Dark Horse Comics | 81 | 1 |
| Zuko | Dark Horse Comics | 79 | 2 |
| Hellboy | Dark Horse Comics | 78 | 3 |
| Spawn | Image Comics | 78 | 1 |
| Invincible | Image Comics | 78 | 2 |
| Savage Dragon | Image Comics | 78 | 3 |
| Sentry | Marvel Comics | 92 | 1 |
| Moon Knight | Marvel Comics | 92 | 2 |
| Man-Thing | Marvel Comics | 92 | 3 |

Ровно 12 строк: по три на издательство. При равной силе место определяется меньшим `id` ради стабильности, а не превосходства персонажа. Общий `LIMIT 3` дал бы только три строки всего.

### [09 — равенства](queries/09_ties.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read queries/09_ties.sql"`

| alias | power_level | row_number_pos | rank_pos | dense_rank_pos |
|---|---:|---:|---:|---:|
| A | 92 | 1 | 1 | 1 |
| B | 92 | 2 | 1 | 1 |
| C | 88 | 3 | 3 | 2 |
| D | 86 | 4 | 4 | 3 |
| E | 86 | 5 | 4 | 3 |

Это вымышленные значения в `VALUES`, не изменение базы. `ROW_NUMBER <= 3` даёт ровно A, B, C; `RANK <= 3` здесь тоже A, B, C, но с пропущенным местом 2; `DENSE_RANK <= 3` даёт все пять строк с тремя разными значениями. `id` не входит в сортировку окон `RANK` и `DENSE_RANK`, чтобы сохранить равенства.

## Решения заданий

### [01 — два COUNT](solutions/01_counts.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/01_counts.sql"`

| heroes_total | years_known |
|---:|---:|
| 412 | 350 |

Из 412 строк у 350 год не равен `NULL`. Ошибка — ожидать, что `COUNT(column)` считает пропуски.

### [02 — условия](solutions/02_where_having.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/02_where_having.sql"`

| publisher | villains_count |
|---|---:|
| DC Comics | 43 |
| Marvel Comics | 35 |

`WHERE` отбирает записи злодеев, `HAVING` отбирает группы по их количеству. Это два разных этапа.

### [03 — персонажи после JOIN](solutions/03_join_counts.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/03_join_counts.sql"`

| heroes_total |
|---:|
| 412 |

`LEFT JOIN` сохраняет персонажей без записанных связей, а `COUNT(DISTINCT h.id)` убирает повторы в этом счётчике. `INNER JOIN` дал бы 341; `DISTINCT` не возвращает исключённые строки.

### [04 — знаменатель доли](solutions/04_shares.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/04_shares.sql"`

| publisher | heroes_count | villains_count | villains_pct |
|---|---:|---:|---:|
| DC Comics | 157 | 43 | 27.4 |
| Marvel Comics | 152 | 35 | 23.0 |
| Dark Horse Comics | 52 | 3 | 5.8 |
| Image Comics | 51 | 3 | 5.9 |

Условие перенесено в `CASE` числителя, поэтому знаменатель включает всех персонажей издательства. Для DC это 43 из 157, или 27.4% после округления; `WHERE alignment='villain'` дал бы 100%.

### [05 — топ внутри группы](solutions/05_top.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/05_top.sql"`

| alias | publisher | power_level | position |
|---|---|---:|---:|
| Captain Marvel | DC Comics | 92 | 1 |
| Etrigan the Demon | DC Comics | 92 | 2 |
| Doctor Manhattan | DC Comics | 92 | 3 |
| Ash Williams | Dark Horse Comics | 81 | 1 |
| Zuko | Dark Horse Comics | 79 | 2 |
| Hellboy | Dark Horse Comics | 78 | 3 |
| Spawn | Image Comics | 78 | 1 |
| Invincible | Image Comics | 78 | 2 |
| Savage Dragon | Image Comics | 78 | 3 |
| Sentry | Marvel Comics | 92 | 1 |
| Moon Knight | Marvel Comics | 92 | 2 |
| Man-Thing | Marvel Comics | 92 | 3 |

`PARTITION BY` запускает нумерацию заново для каждого издательства; общий `LIMIT 3` дал бы три строки всего. `id` задаёт стабильный порядок при равенстве силы.

### [06 — ранги](solutions/06_ties.sql)

`sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/06_ties.sql"`

| alias | power_level | row_number_pos | rank_pos | dense_rank_pos |
|---|---:|---:|---:|---:|
| A | 92 | 1 | 1 | 1 |
| B | 92 | 2 | 1 | 1 |
| C | 88 | 3 | 3 | 2 |
| D | 86 | 4 | 4 | 3 |
| E | 86 | 5 | 4 | 3 |

`ROW_NUMBER <= 3` выбирает ровно три строки, `DENSE_RANK <= 3` — три разных значения и здесь все пять строк. `RANK` оставляет пропуски мест после равенств; добавление `id` внутрь его окна разрушило бы равенства.
