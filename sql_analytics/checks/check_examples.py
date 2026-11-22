"""Интеграционная проверка фиксированной базы и независимых SQL-примеров."""

from __future__ import annotations

import hashlib
import sqlite3
import sys
from collections import Counter
from contextlib import closing
from math import isclose
from pathlib import Path
from time import perf_counter


ROOT = Path(__file__).resolve().parents[1]
DATABASE = ROOT / "superheroes.sqlite"
DATABASE_SHA256 = "b850508bb0150ba7fc3ec392e8d3f0029533f41164a95102c73b1f46f23e4138"
QUERY_FILES = (
    "00_preview.sql",
    "01_aggregates.sql",
    "02_group_by.sql",
    "03_where_having.sql",
    "04_join_trap.sql",
    "05_case_shares.sql",
    "06_cte_report.sql",
    "07_window_average.sql",
    "08_top_per_publisher.sql",
    "09_ties.sql",
)
SOLUTION_FILES = (
    "01_counts.sql",
    "02_where_having.sql",
    "03_join_counts.sql",
    "04_shares.sql",
    "05_top.sql",
    "06_ties.sql",
)
EXPECTED_FILES = tuple(Path("queries") / name for name in QUERY_FILES) + tuple(
    Path("solutions") / name for name in SOLUTION_FILES
)
TABLE_COUNTS = {
    "publishers": 4,
    "teams": 8,
    "heroes": 412,
    "powers": 36,
    "hero_powers": 1047,
    "sources": 416,
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def digest() -> str:
    return hashlib.sha256(DATABASE.read_bytes()).hexdigest()


def connect() -> sqlite3.Connection:
    return sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True)


def same(actual: object, expected: object) -> bool:
    if isinstance(expected, float):
        return isinstance(actual, (int, float)) and isclose(
            actual, expected, rel_tol=0, abs_tol=0.005
        )
    if isinstance(expected, (tuple, list)):
        return (
            isinstance(actual, type(expected))
            and len(actual) == len(expected)
            and all(same(a, e) for a, e in zip(actual, expected))
        )
    return actual == expected


def check_result(name: Path, actual: list[tuple]) -> None:
    key = name.as_posix()
    expected = {
        "queries/00_preview.sql": [
            (1, "Spider-Man", 83),
            (2, "Iron Man", 83),
            (3, "Captain America", 83),
            (4, "Thor", 83),
            (5, "Hulk", 78),
            (6, "Black Widow", 78),
            (7, "Hawkeye", 74),
            (8, "Wolverine", 78),
        ],
        "queries/01_aggregates.sql": [(412, 350, 62, 19, 92, 68.01)],
        "queries/02_group_by.sql": [
            ("DC Comics", 157, 149, 77.72),
            ("Marvel Comics", 152, 148, 75.91),
            ("Dark Horse Comics", 52, 33, 43.5),
            ("Image Comics", 51, 20, 39.59),
        ],
        "queries/03_where_having.sql": [
            ("DC Comics", 43),
            ("Marvel Comics", 35),
        ],
        "queries/04_join_trap.sql": [(1118, 412, 1047)],
        "queries/05_case_shares.sql": [
            ("DC Comics", 157, 43, 27.4),
            ("Marvel Comics", 152, 35, 23.0),
            ("Dark Horse Comics", 52, 3, 5.8),
            ("Image Comics", 51, 3, 5.9),
        ],
        "queries/06_cte_report.sql": [
            ("DC Comics", 157, 493, 3.14),
            ("Marvel Comics", 152, 465, 3.06),
            ("Dark Horse Comics", 52, 32, 0.62),
            ("Image Comics", 51, 57, 1.12),
        ],
        "queries/07_window_average.sql": [
            (id_, alias, "Marvel Comics", power, 75.91)
            for id_, alias, power in (
                (1, "Spider-Man", 83),
                (2, "Iron Man", 83),
                (3, "Captain America", 83),
                (4, "Thor", 83),
                (5, "Hulk", 78),
                (6, "Black Widow", 78),
                (7, "Hawkeye", 74),
                (8, "Wolverine", 78),
            )
        ],
        "queries/08_top_per_publisher.sql": [
            ("Captain Marvel", "DC Comics", 92, 1),
            ("Etrigan the Demon", "DC Comics", 92, 2),
            ("Doctor Manhattan", "DC Comics", 92, 3),
            ("Ash Williams", "Dark Horse Comics", 81, 1),
            ("Zuko", "Dark Horse Comics", 79, 2),
            ("Hellboy", "Dark Horse Comics", 78, 3),
            ("Spawn", "Image Comics", 78, 1),
            ("Invincible", "Image Comics", 78, 2),
            ("Savage Dragon", "Image Comics", 78, 3),
            ("Sentry", "Marvel Comics", 92, 1),
            ("Moon Knight", "Marvel Comics", 92, 2),
            ("Man-Thing", "Marvel Comics", 92, 3),
        ],
        "queries/09_ties.sql": [
            ("A", 92, 1, 1, 1),
            ("B", 92, 2, 1, 1),
            ("C", 88, 3, 3, 2),
            ("D", 86, 4, 4, 3),
            ("E", 86, 5, 4, 3),
        ],
        "solutions/01_counts.sql": [(412, 350)],
        "solutions/02_where_having.sql": [
            ("DC Comics", 43),
            ("Marvel Comics", 35),
        ],
        "solutions/03_join_counts.sql": [(412,)],
    }
    expected.update({
        "solutions/04_shares.sql": expected["queries/05_case_shares.sql"],
        "solutions/05_top.sql": expected["queries/08_top_per_publisher.sql"],
        "solutions/06_ties.sql": expected["queries/09_ties.sql"],
    })
    require(same(actual, expected[key]), f"{key}: результат не совпал с опорными данными: {actual!r}")
    if key == "queries/06_cte_report.sql":
        require(sum(row[1] for row in actual) == 412, f"{key}: неверная сумма персонажей")
        require(sum(row[2] for row in actual) == 1047, f"{key}: неверная сумма связей")
    if key == "queries/08_top_per_publisher.sql":
        positions = Counter(row[1] for row in actual)
        require(len(actual) == 12 and set(positions.values()) == {3}, f"{key}: ожидается по 3 строки на 4 издательства")


def run_file(name: Path) -> tuple[list[tuple], float]:
    path = ROOT / name
    sql = path.read_text(encoding="utf-8")
    with closing(connect()) as connection:
        started = perf_counter()
        cursor = connection.execute(sql)
        require(cursor.description is not None, f"{name}: запрос не вернул таблицу")
        rows = cursor.fetchall()
        elapsed_ms = (perf_counter() - started) * 1000
    return rows, elapsed_ms


def main() -> None:
    require(DATABASE.is_file(), f"База не найдена: {DATABASE}")
    require(digest() == DATABASE_SHA256, "SHA-256 базы не совпадает с фиксированной версией")
    require(sqlite3.sqlite_version_info >= (3, 25, 0), "SQLite должен быть версии 3.25.0 или новее")
    for directory, expected in (("queries", QUERY_FILES), ("solutions", SOLUTION_FILES)):
        actual = {path.name for path in (ROOT / directory).glob("*.sql")}
        require(actual == set(expected), f"{directory}: неверный набор SQL-файлов: {actual}")
    with closing(connect()) as connection:
        require(connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "integrity_check не прошёл")
        require(connection.execute("PRAGMA foreign_key_check").fetchall() == [], "foreign_key_check не прошёл")
        for table, count in TABLE_COUNTS.items():
            actual = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            require(actual == count, f"{table}: ожидалось {count}, получено {actual}")
    first_results = {}
    times = {}
    for name in EXPECTED_FILES:
        rows, elapsed_ms = run_file(name)
        check_result(name, rows)
        first_results[name] = rows
        times[name] = elapsed_ms
    for name in reversed(EXPECTED_FILES):
        rows, _ = run_file(name)
        require(same(rows, first_results[name]), f"{name}: результат зависит от порядка запуска")
    require(digest() == DATABASE_SHA256, "SHA-256 базы изменился после запуска")
    print(f"OK: {len(EXPECTED_FILES)} файлов, прямой и обратный порядок, новые read-only соединения")
    print(f"SQLite для Python: {sqlite3.sqlite_version}; SHA-256 до и после: {DATABASE_SHA256}")
    print("Время выполнения SQL и fetchall в первом проходе (мс):")
    for name, elapsed_ms in times.items():
        print(f"  {name.as_posix()}: {elapsed_ms:.3f}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, sqlite3.Error) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        raise SystemExit(1) from error
