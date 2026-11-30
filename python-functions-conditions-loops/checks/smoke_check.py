"""Run every educational script from two working directories."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "00-call-results/demo.py": "Сообщение: Привет!\nДлина: 7\nЛимит: 20\nОстаток: 13\n",
    "01-own-function/demo.py": (
        "Остаток для первого сообщения: 13\n"
        "Остаток для второго сообщения: 11\n"
        "Остаток при лимите 10: 3\n"
    ),
    "examples/01-print-vs-return.py": (
        "Функция с print:\n13\nСохранённое значение: None\n"
        "Функция с return:\nСохранённое значение: 13\n"
    ),
    "02-if-else/demo.py": (
        "20 <= 20: True\n21 <= 20: False\n"
        "7 символов: Допустимая длина\n"
        "20 символов: Допустимая длина\n"
        "21 символ: Слишком длинное\n"
    ),
    "03-elif-empty/demo.py": (
        "Пустая строка: Пустое сообщение\n"
        "20 символов: Допустимая длина\n"
        "21 символ: Слишком длинное\n"
    ),
    "04-for-counter/demo.py": (
        "Восклицательных знаков: 3\n"
        "Без восклицаний: 0\n"
        "Пустая строка: 0\n"
    ),
    "examples/02-while-counter.py": "1\n2\n3\nГотово!\n",
    "examples/03-for-range.py": "1\n2\n3\nГотово!\n",
    "05-message-report/demo.py": (
        "Сообщение: [Да! Нет!!]\n"
        "Длина: 9\nЛимит: 20\nОстаток: 11\n"
        "Статус: Допустимая длина\nВосклицательных знаков: 3\n\n"
        "Сообщение: []\n"
        "Длина: 0\nЛимит: 20\nОстаток: 20\n"
        "Статус: Пустое сообщение\nВосклицательных знаков: 0\n\n"
        "Сообщение: [12345678901234567890]\n"
        "Длина: 20\nЛимит: 20\nОстаток: 0\n"
        "Статус: Допустимая длина\nВосклицательных знаков: 0\n\n"
        "Сообщение: [123456789012345678901]\n"
        "Длина: 21\nЛимит: 20\nОстаток: -1\n"
        "Статус: Слишком длинное\nВосклицательных знаков: 0\n\n"
    ),
    "exercises/01-boundary/buggy.py": "Статус: Слишком длинное\n",
    "exercises/01-boundary/solution.py": "Статус: Допустимая длина\n",
    "exercises/02-return-in-loop/buggy.py": "Восклицательных знаков: 0\n",
    "exercises/02-return-in-loop/solution.py": "Восклицательных знаков: 3\n",
    "reserve/01-default-parameter/demo.py": "Стандартный лимит: 13\nЛимит 10: 3\n",
    "reserve/02-early-search/demo.py": (
        "Есть восклицание: True\n"
        "Без восклицаний: False\n"
        "Пустая строка: False\n"
    ),
}


def check_one(relative_path, expected, cwd, script_argument):
    try:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", script_argument],
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise AssertionError(f"{relative_path} из {cwd}: превышен тайм-аут 5 секунд") from error

    stdout = result.stdout.replace("\r\n", "\n")
    stderr = result.stderr.replace("\r\n", "\n")
    if result.returncode != 0:
        raise AssertionError(
            f"{relative_path} из {cwd}: код завершения {result.returncode}; stderr: {stderr!r}"
        )
    if stderr:
        raise AssertionError(f"{relative_path} из {cwd}: непустой stderr: {stderr!r}")
    if stdout != expected:
        raise AssertionError(
            f"{relative_path} из {cwd}: stdout отличается\n"
            f"Ожидалось: {expected!r}\nПолучено: {stdout!r}"
        )


def main():
    runs = 0
    for relative_path, expected in EXPECTED.items():
        script = ROOT / relative_path
        check_one(relative_path, expected, ROOT, relative_path)
        runs += 1
        check_one(relative_path, expected, script.parent, script.name)
        runs += 1
    print(f"OK: {len(EXPECTED)} scripts, {runs} runs, 0 errors.")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"Ошибка smoke-check: {error}", file=sys.stderr)
        raise SystemExit(1) from error
