from model import QuestService, RewardHistory


if __name__ == "__main__":
    history = RewardHistory()
    service = QuestService(history)
    print(service.complete("Поймать гоблина", 3))
    print(f"История: {len(history.entries)} запись")
