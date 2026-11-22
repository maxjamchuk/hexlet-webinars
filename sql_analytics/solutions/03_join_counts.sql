-- Вопрос: как посчитать персонажей после LEFT JOIN со способностями?
-- Новая идея: DISTINCT по id устраняет повторы персонажей в этом счётчике.
-- Одна строка результата — число персонажей с сохранёнными строками без связей.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/03_join_counts.sql"
-- Ожидается: 412. INNER JOIN оставил бы 341 персонажа;
-- DISTINCT не возвращает строки, исключённые типом JOIN.
SELECT COUNT(DISTINCT h.id) AS heroes_total
FROM heroes AS h
LEFT JOIN hero_powers AS hp ON hp.hero_id = h.id;
