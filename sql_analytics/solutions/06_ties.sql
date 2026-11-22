-- Вопрос: как распределяются места для 92, 92, 88, 86, 86?
-- Новая идея: ROW_NUMBER даёт ровно три строки при <= 3;
-- DENSE_RANK <= 3 даёт три разных значения и здесь все пять строк.
-- Одна строка результата — вымышленная запись A–E из VALUES.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/06_ties.sql"
-- Ожидается: RANK — 1,1,3,4,4; DENSE_RANK — 1,1,2,3,3.
-- RANK <= 3 здесь даёт A, B, C. id отсутствует в двух окнах рангов,
-- иначе равные значения получили бы разные места.
WITH scores(id, alias, power_level) AS (
    VALUES
        (1, 'A', 92),
        (2, 'B', 92),
        (3, 'C', 88),
        (4, 'D', 86),
        (5, 'E', 86)
)
SELECT
    alias,
    power_level,
    ROW_NUMBER() OVER (
        ORDER BY power_level DESC, id
    ) AS row_number_pos,
    RANK() OVER (
        ORDER BY power_level DESC
    ) AS rank_pos,
    DENSE_RANK() OVER (
        ORDER BY power_level DESC
    ) AS dense_rank_pos
FROM scores
ORDER BY power_level DESC, id;
