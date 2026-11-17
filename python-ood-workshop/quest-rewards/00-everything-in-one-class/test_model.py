import io
import unittest
from contextlib import redirect_stdout

from model import QuestManager


class QuestManagerTests(unittest.TestCase):
    def test_reward_print_and_history(self):
        manager = QuestManager()
        output = io.StringIO()
        with redirect_stdout(output):
            manager.complete("Поймать гоблина", 3)
        self.assertEqual(output.getvalue(),
                         "Квест «Поймать гоблина»: 300 монет\n")
        self.assertEqual(manager.history, [("Поймать гоблина", 300)])
