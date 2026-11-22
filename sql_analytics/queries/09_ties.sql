-- Вопрос: какие места получают равные значения силы?
-- Новая идея: ROW_NUMBER, RANK и DENSE_RANK задают разные правила рейтинга.
-- Одна строка результата — вымышленная запись A–E из VALUES, не из базы.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/09_ties.sql"
-- Ожидается: A/B получают rank_pos=1, C — 3, D/E — 4.
-- id нужен для ROW_NUMBER и внешнего порядка; в RANK/DENSE_RANK
-- его нет, иначе равные значения перестанут делить место.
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
