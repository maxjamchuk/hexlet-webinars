-- Вопрос: почему WHERE alignment='villain' превратил долю в 100%?
-- Новая идея: условие в CASE считает числитель, не сокращая знаменатель.
-- Одна строка результата — одно издательство; unknown остаётся в знаменателе.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read solutions/04_shares.sql"
-- Ожидается: DC Comics — 43/157 = 27.4% после округления.
-- 100.0 задаёт вещественное деление. NULLIF обозначает неопределённую
-- долю при нулевом знаменателе; в этих непустых группах он не равен нулю.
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
