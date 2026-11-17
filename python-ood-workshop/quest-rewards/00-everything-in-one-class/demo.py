from model import QuestManager


if __name__ == "__main__":
    manager = QuestManager()
    manager.complete("Поймать гоблина", 3)
    print(f"История: {len(manager.history)} запись")
