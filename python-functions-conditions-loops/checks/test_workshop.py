import contextlib
import io
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_script(relative_path):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        functions = runpy.run_path(str(ROOT / relative_path))
    return functions


def call_and_capture(function, *args):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        result = function(*args)
    return result, output.getvalue()


class WorkshopTests(unittest.TestCase):
    def test_remaining_in_both_stages(self):
        cases = (
            ("Привет!", 20, 13),
            ("", 20, 20),
            ("12345678901234567890", 20, 0),
            ("123456789012345678901", 20, -1),
            ("", 0, 0),
            ("а", 0, -1),
        )
        for path in ("01-own-function/demo.py", "05-message-report/demo.py"):
            function = load_script(path)["get_remaining"]
            for message, limit, expected in cases:
                with self.subTest(path=path, message=message, limit=limit):
                    self.assertEqual(call_and_capture(function, message, limit), (expected, ""))

    def test_two_branch_status(self):
        function = load_script("02-if-else/demo.py")["get_length_status"]
        for length, expected in (
            (19, "Допустимая длина"),
            (20, "Допустимая длина"),
            (21, "Слишком длинное"),
        ):
            with self.subTest(length=length):
                self.assertEqual(call_and_capture(function, "a" * length, 20), (expected, ""))

    def test_three_branch_status_in_both_stages(self):
        cases = (
            ("", 20, "Пустое сообщение"),
            ("a" * 19, 20, "Допустимая длина"),
            ("a" * 20, 20, "Допустимая длина"),
            ("a" * 21, 20, "Слишком длинное"),
            ("   ", 20, "Допустимая длина"),
            ("", 0, "Пустое сообщение"),
            ("a", 0, "Слишком длинное"),
        )
        for path in ("03-elif-empty/demo.py", "05-message-report/demo.py"):
            function = load_script(path)["get_length_status"]
            for message, limit, expected in cases:
                with self.subTest(path=path, message=message, limit=limit):
                    self.assertEqual(call_and_capture(function, message, limit), (expected, ""))

    def test_exclamation_count_in_both_stages(self):
        cases = (
            ("", 0),
            ("Привет", 0),
            ("!", 1),
            ("!!!", 3),
            ("а!", 1),
            ("!а", 1),
            ("Да! Нет!!", 3),
            ("", 0),
            ("!", 1),
        )
        for path in ("04-for-counter/demo.py", "05-message-report/demo.py"):
            function = load_script(path)["count_exclamations"]
            for message, expected in cases:
                with self.subTest(path=path, message=message):
                    self.assertEqual(call_and_capture(function, message), (expected, ""))

    def test_print_and_return_are_different(self):
        functions = load_script("examples/01-print-vs-return.py")
        self.assertEqual(
            call_and_capture(functions["print_remaining"], "Привет!", 20),
            (None, "13\n"),
        )
        self.assertEqual(
            call_and_capture(functions["get_remaining"], "Привет!", 20),
            (13, ""),
        )

    def test_boundary_solution(self):
        function = load_script("exercises/01-boundary/solution.py")["get_length_status"]
        for length, expected in (
            (19, "Допустимая длина"),
            (20, "Допустимая длина"),
            (21, "Слишком длинное"),
        ):
            with self.subTest(length=length):
                self.assertEqual(function("a" * length, 20), expected)

    def test_return_after_loop_solution(self):
        function = load_script("exercises/02-return-in-loop/solution.py")["count_exclamations"]
        self.assertEqual(function(""), 0)
        self.assertEqual(function("Да! Нет!!"), 3)
        self.assertEqual(function("!!!"), 3)

    def test_default_parameter(self):
        function = load_script("reserve/01-default-parameter/demo.py")["get_remaining"]
        self.assertEqual(function("Привет!"), 13)
        self.assertEqual(function("Привет!", 10), 3)

    def test_early_search(self):
        function = load_script("reserve/02-early-search/demo.py")["has_exclamation"]
        for message, expected in (
            ("", False),
            ("Привет", False),
            ("!а", True),
            ("а!", True),
        ):
            with self.subTest(message=message):
                self.assertEqual(function(message), expected)

    def test_single_report_and_return_value(self):
        function = load_script("05-message-report/demo.py")["show_report"]
        expected = (
            "Сообщение: [Да! Нет!!]\n"
            "Длина: 9\n"
            "Лимит: 20\n"
            "Остаток: 11\n"
            "Статус: Допустимая длина\n"
            "Восклицательных знаков: 3\n\n"
        )
        self.assertEqual(call_and_capture(function, "Да! Нет!!", 20), (None, expected))


if __name__ == "__main__":
    unittest.main()
