-- Вопрос: почему общий LIMIT 3 не даёт три строки каждому издательству?
-- Новая идея: PARTITION BY задаёт отдельную нумерацию в каждой группе.
-- Одна строка результата — персонаж из тройки своего издательства.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/05_top.sql"
-- Ожидается: 12 строк; обычный LIMIT 3 дал бы 3 строки всего.
-- При равной силе меньший id задаёт стабильное техническое место.
WITH ranked AS (
    SELECT
        h.id,
        h.alias,
        p.name AS publisher,
        h.power_level,
        ROW_NUMBER() OVER (
            PARTITION BY h.publisher_id
            ORDER BY h.power_level DESC, h.id
        ) AS position
    FROM heroes AS h
    JOIN publishers AS p ON p.id = h.publisher_id
)
SELECT alias, publisher, power_level, position
FROM ranked
WHERE position <= 3
ORDER BY publisher, position;
