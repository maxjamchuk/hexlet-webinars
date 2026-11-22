-- Вопрос: сколько персонажей и записанных связей со способностями у издательств?
-- Новая идея: CTE сначала сворачивает связи до одной строки на персонажа.
-- Одна строка итогового результата — одно издательство.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/06_cte_report.sql"
-- Ожидается: в сумме 412 персонажей и 1047 записанных связей.
-- Нулевые записи входят в AVG; это среднее по каталогу, не реальная сила.
-- WITH действует внутри запроса и не гарантирует материализацию или ускорение.
WITH hero_power_counts AS (
    SELECT
        h.id,
        h.publisher_id,
        COUNT(hp.power_id) AS recorded_power_count
    FROM heroes AS h
    LEFT JOIN hero_powers AS hp ON hp.hero_id = h.id
    GROUP BY h.id, h.publisher_id
)
SELECT
    p.name AS publisher,
    COUNT(*) AS heroes_count,
    SUM(hpc.recorded_power_count) AS recorded_power_links,
    ROUND(AVG(hpc.recorded_power_count), 2) AS avg_recorded_powers
FROM hero_power_counts AS hpc
JOIN publishers AS p ON p.id = hpc.publisher_id
GROUP BY p.id, p.name
ORDER BY heroes_count DESC, p.name;
