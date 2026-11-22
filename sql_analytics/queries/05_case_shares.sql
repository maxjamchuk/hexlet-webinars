-- Вопрос: какова доля злодеев среди всех персонажей каждого издательства?
-- Новая идея: CASE считает числитель по условию, сохраняя полный знаменатель.
-- Одна строка результата — одно издательство; unknown входит в знаменатель.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/05_case_shares.sql"
-- Ожидается: DC Comics — 43 из 157, или 27.4%.
-- WHERE alignment = 'villain' изменил бы знаменатель и дал 100%.
-- 100.0 обеспечивает вещественное деление; NULLIF показывает правило:
-- при нулевом знаменателе доля не определена. Здесь группы непустые.
SELECT
    p.name AS publisher,
    COUNT(*) AS heroes_count,
    SUM(CASE WHEN h.alignment = 'villain' THEN 1 ELSE 0 END)
        AS villains_count,
    ROUND(
        100.0 * SUM(
            CASE WHEN h.alignment = 'villain' THEN 1 ELSE 0 END
        ) / NULLIF(COUNT(*), 0),
        1
    ) AS villains_pct
FROM heroes AS h
JOIN publishers AS p ON p.id = h.publisher_id
GROUP BY p.id, p.name
ORDER BY heroes_count DESC, p.name;
