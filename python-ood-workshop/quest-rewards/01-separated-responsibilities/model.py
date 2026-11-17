def calculate_reward(difficulty):
    return difficulty * 100


def format_reward(quest_name, amount):
    return f"Квест «{quest_name}»: {amount} монет"


class RewardHistory:
    def __init__(self):
        self.entries = []

    def add(self, quest_name, amount):
        self.entries.append((quest_name, amount))


class QuestService:
    def __init__(self, history):
        self.history = history

    def complete(self, quest_name, difficulty):
        amount = calculate_reward(difficulty)
        self.history.add(quest_name, amount)
        return format_reward(quest_name, amount)
