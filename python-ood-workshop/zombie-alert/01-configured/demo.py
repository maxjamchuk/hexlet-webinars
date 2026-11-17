from model import ZombieAlarm


if __name__ == "__main__":
    north = ZombieAlarm("Север", threshold=5, radius=100)
    south = ZombieAlarm("Юг", threshold=10, radius=300)
    print(north.check(7))
    print(south.check(7))
