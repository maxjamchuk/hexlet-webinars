import unittest

from model import QuestService, RewardHistory, calculate_reward, format_reward


class QuestTests(unittest.TestCase):
    def test_calculation_and_format(self):
        self.assertEqual(calculate_reward(3), 300)
        self.assertEqual(format_reward("Поймать гоблина", 300),
                         "Квест «Поймать гоблина»: 300 монет")

    def test_service_and_history(self):
        history = RewardHistory()
        message = QuestService(history).complete("Поймать гоблина", 3)
        self.assertEqual(message, "Квест «Поймать гоблина»: 300 монет")
        self.assertEqual(history.entries, [("Поймать гоблина", 300)])
