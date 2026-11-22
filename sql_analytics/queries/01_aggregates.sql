-- Вопрос: сколько персонажей, известных годов и пропусков в каталоге?
-- Новая идея: COUNT(*) считает строки, COUNT(column) и AVG пропускают NULL.
-- Одна строка результата — сводка всего каталога.
-- Запуск: sqlite3 -readonly -header -column superheroes.sqlite ".read queries/01_aggregates.sql"
-- Ожидается: 412 персонажей, 350 известных и 62 неизвестных года.
-- Не заменяйте неизвестный год нулём: это исказит среднее по годам.
SELECT
    COUNT(*) AS heroes_total,
    COUNT(first_appearance_year) AS years_known,
    COUNT(*) - COUNT(first_appearance_year) AS years_missing,
    MIN(power_level) AS min_power,
    MAX(power_level) AS max_power,
    ROUND(AVG(power_level), 2) AS avg_power
FROM heroes;
