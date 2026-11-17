class QuestManager:
    def __init__(self):
        self.history = []

    def complete(self, quest_name, difficulty):
        amount = difficulty * 100
        message = f"Квест «{quest_name}»: {amount} монет"
        print(message)
        self.history.append((quest_name, amount))
