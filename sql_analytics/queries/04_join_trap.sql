-- Вопрос: останется ли COUNT(*) равным 412 после LEFT JOIN со способностями?
-- Новая идея: одна строка JOIN представляет связь персонажа с записанной способностью;
-- у 71 персонажа без таких связей остаётся строка с NULL справа.
-- Одна строка результата — три разных счётчика для одного соединения.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/04_join_trap.sql"
-- Ожидается: 1118 строк = 1047 связей + 71 строка без связи; героев 412.
-- COUNT(hp.power_id) пропускает NULL справа. DISTINCT здесь считает героев,
-- но не лечит любой агрегат: AVG(DISTINCT power_level) удалит совпадающие
-- значения разных персонажей. INNER JOIN оставил бы только 341 героя;
-- DISTINCT не может вернуть потерянные строки.
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT h.id) AS heroes_total,
    COUNT(hp.power_id) AS recorded_power_links
FROM heroes AS h
LEFT JOIN hero_powers AS hp ON hp.hero_id = h.id;
