-- Вопрос: что вернут COUNT(*) и COUNT(first_appearance_year)?
-- Новая идея: COUNT(column) не считает NULL.
-- Одна строка результата — два счётчика всего каталога.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/01_counts.sql"
-- Ожидается: heroes_total=412, years_known=350.
-- Ошибка: считать, что COUNT(column) включает неизвестные годы.
SELECT
    COUNT(*) AS heroes_total,
    COUNT(first_appearance_year) AS years_known
FROM heroes;
