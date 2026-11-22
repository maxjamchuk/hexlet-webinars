-- Вопрос: где поставить условия о злодеях и минимуме десяти записей?
-- Новая идея: WHERE фильтрует строки, HAVING — группы.
-- Одна строка результата — издательство с десятью и более злодеями.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/02_where_having.sql"
-- Ожидается: DC Comics — 43, Marvel Comics — 35.
SELECT p.name AS publisher, COUNT(*) AS villains_count
FROM heroes AS h
JOIN publishers AS p ON p.id = h.publisher_id
WHERE h.alignment = 'villain'
GROUP BY p.id, p.name
HAVING COUNT(*) >= 10
ORDER BY villains_count DESC, p.name;
