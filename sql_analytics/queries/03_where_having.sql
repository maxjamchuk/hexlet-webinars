-- Вопрос: где не менее десяти записей о злодеях?
-- Новая идея: WHERE отбирает строки, HAVING отбирает готовые группы.
-- Одна строка результата — издательство после отбора групп.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/03_where_having.sql"
-- Ожидается: DC Comics — 43, Marvel Comics — 35.
-- Учебный логический порядок: FROM/JOIN → WHERE → GROUP BY/агрегаты → HAVING → SELECT → ORDER BY.
-- Это не физический план выполнения СУБД.
SELECT p.name AS publisher, COUNT(*) AS villains_count
FROM heroes AS h
JOIN publishers AS p ON p.id = h.publisher_id
WHERE h.alignment = 'villain'
GROUP BY p.id, p.name
HAVING COUNT(*) >= 10
ORDER BY villains_count DESC, p.name;
