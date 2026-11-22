-- Вопрос: какие записи находятся в основной таблице?
-- Новая идея: повторение SELECT, FROM, ORDER BY и LIMIT.
-- Одна строка результата — один персонаж.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/00_preview.sql"
-- Ожидается: 8 строк; первая — Spider-Man, последняя — Wolverine.
SELECT id, alias, power_level
FROM heroes
ORDER BY id
LIMIT 8;
