-- Вопрос: сколько персонажей каждого издательства в учебном каталоге?
-- Новая идея: GROUP BY и JOIN со справочником издательств.
-- Одна строка результата — одно издательство; это не рыночная доля.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/02_group_by.sql"
-- Ожидается: DC Comics 157, Marvel Comics 152, Dark Horse Comics 52, Image Comics 51.
-- У каждого героя ровно одно издательство: этот JOIN не размножает героев.
SELECT
    p.name AS publisher,
    COUNT(*) AS heroes_count,
    COUNT(h.first_appearance_year) AS years_known,
    ROUND(AVG(h.power_level), 2) AS avg_power
FROM heroes AS h
JOIN publishers AS p ON p.id = h.publisher_id
GROUP BY p.id, p.name
ORDER BY heroes_count DESC, p.name;
