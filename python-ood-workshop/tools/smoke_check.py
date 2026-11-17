"""Проверка всех независимых стадий. Запуск: python tools/smoke_check.py."""

from pathlib import Path
import os
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
STAGES = {
    "zombie-alert/00-hardcoded": "Север: ТРЕВОГА — 7 зомби (порог: 5, радиус: 100 м)\n",
    "zombie-alert/01-configured": (
        "Север: ТРЕВОГА — 7 зомби (порог: 5, радиус: 100 м)\n"
        "Юг: спокойно — 7 зомби (порог: 10, радиус: 300 м)\n"
    ),
    "zombie-alert/02-live-reconfiguration": (
        "До: Север: спокойно — 7 зомби (порог: 10, радиус: 100 м)\n"
        "После: Север: ТРЕВОГА — 7 зомби (порог: 5, радиус: 100 м)\n"
    ),
    "characters/00-flat-objects": (
        "Тот же id, разные объекты: False\n"
        "Координаты совпадают: True\n"
    ),
    "characters/01-identity-and-values": (
        "Координаты равны: True\n"
        "Разные Бобы равны: False\n"
        "Тот же персонаж равен копии: True\n"
        "Это один объект в памяти: False\n"
    ),
    "characters/02-composition": (
        "До перемещения: (10, 20), здоровье: 80/100\n"
        "После перемещения: (11, 20), здоровье: 80/100\n"
        "Старая позиция: (10, 20)\n"
    ),
    "potions/00-long-constructor": (
        "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый\n"
    ),
    "potions/01-fluent-interface": (
        "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый\n"
    ),
    "potions/02-builder": (
        "Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый\n"
    ),
    "quest-rewards/00-everything-in-one-class": (
        "Квест «Поймать гоблина»: 300 монет\nИстория: 1 запись\n"
    ),
    "quest-rewards/01-separated-responsibilities": (
        "Квест «Поймать гоблина»: 300 монет\nИстория: 1 запись\n"
    ),
}


def run(*arguments):
    return subprocess.run(
        [sys.executable, *arguments], cwd=ROOT, capture_output=True,
        text=True, encoding="utf-8", timeout=10, check=False,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )


def main():
    passed = failed = test_cases = 0
    for stage, expected in STAGES.items():
        for kind, arguments in (
            ("demo", [f"{stage}/demo.py"]),
            ("tests", ["-m", "unittest", "discover", "-s", stage,
                       "-p", "test_*.py", "-v"]),
        ):
            try:
                result = run(*arguments)
                error = None
                if result.returncode != 0:
                    error = f"код завершения {result.returncode}: {result.stderr}"
                elif kind == "demo" and result.stdout != expected:
                    error = f"stdout: {result.stdout!r}; ожидалось: {expected!r}"
                elif kind == "tests":
                    match = re.search(r"Ran (\d+) tests?", result.stderr)
                    if not match or int(match.group(1)) == 0 or "OK" not in result.stderr:
                        error = f"unittest не выполнил тесты: {result.stderr}"
            except (OSError, subprocess.TimeoutExpired) as exception:
                error = str(exception)
            if error:
                failed += 1
                print(f"FAIL {stage} {kind}: {error}")
            else:
                passed += 1
                if kind == "tests":
                    test_cases += int(match.group(1))
                print(f"PASS {stage} {kind}")
    print(f"SUMMARY: {passed} passed, {failed} failed of {passed + failed} "
          f"checks; {test_cases} test cases")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
