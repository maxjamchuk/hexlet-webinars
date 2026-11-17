from model import ZombieAlarm


if __name__ == "__main__":
    alarm = ZombieAlarm("Север", threshold=10, radius=100)
    print("До:", alarm.check(7))
    alarm.set_threshold(5)
    print("После:", alarm.check(7))
