-- Вопрос: как показать силу персонажа рядом со средним его издательства?
-- Новая идея: AVG() OVER (PARTITION BY ...) сохраняет отдельные строки.
-- Одна строка результата — персонаж; показаны только первые 8 из 412.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/07_window_average.sql"
-- Ожидается: у всех восьми Marvel Comics и среднее издательства 75.91.
-- Среднее рассчитано по всем 152 персонажам Marvel; LIMIT ограничивает вывод.
-- GROUP BY из примера 02 дал бы 4 строки. Без ORDER BY внутри OVER
-- вычисляется среднее всей группы, а не накопительное среднее.
SELECT
    h.id,
    h.alias,
    p.name AS publisher,
    h.power_level,
    ROUND(
        AVG(h.power_level) OVER (PARTITION BY h.publisher_id),
        2
    ) AS publisher_avg_power
FROM heroes AS h
JOIN publishers AS p ON p.id = h.publisher_id
ORDER BY h.id
LIMIT 8;
