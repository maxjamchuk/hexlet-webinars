class ZombieAlarm:
    """Одна фиксированная настройка для любого района."""

    def __init__(self, name):
        self.name = name

    def check(self, count):
        if type(count) is not int or count < 0:
            raise ValueError("count должен быть неотрицательным целым числом")
        status = "ТРЕВОГА" if count >= 5 else "спокойно"
        return f"{self.name}: {status} — {count} зомби (порог: 5, радиус: 100 м)"
