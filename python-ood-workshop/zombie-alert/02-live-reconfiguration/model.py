def positive_int(value, name):
    if type(value) is not int or value <= 0:
        raise ValueError(f"{name} должен быть положительным целым числом")


class ZombieAlarm:
    def __init__(self, name, threshold, radius):
        positive_int(threshold, "threshold")
        positive_int(radius, "radius")
        self.name = name
        self.threshold = threshold
        self.radius = radius

    def set_threshold(self, new_threshold):
        positive_int(new_threshold, "threshold")
        self.threshold = new_threshold

    def check(self, count):
        if type(count) is not int or count < 0:
            raise ValueError("count должен быть неотрицательным целым числом")
        status = "ТРЕВОГА" if count >= self.threshold else "спокойно"
        return (f"{self.name}: {status} — {count} зомби "
                f"(порог: {self.threshold}, радиус: {self.radius} м)")
