-- Вопрос: как выбрать ровно трёх персонажей каждого издательства?
-- Новая идея: ROW_NUMBER нумерует строки отдельно внутри PARTITION BY.
-- Одна строка результата — персонаж из тройки своего издательства.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/08_top_per_publisher.sql"
-- Ожидается: 12 строк, по 3 на издательство.
-- При равной силе меньший id идёт раньше только для стабильного порядка.
-- Внешний WHERE фильтрует уже вычисленные номера из CTE.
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
