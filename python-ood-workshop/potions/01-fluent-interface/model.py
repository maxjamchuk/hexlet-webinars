class Potion:
    def __init__(self, name):
        self.name = name
        self.effect = None
        self.strength = None
        self.duration = None
        self.color = None

    def with_effect(self, effect):
        self.effect = effect
        return self

    def with_strength(self, strength):
        self.strength = strength
        return self

    def with_duration(self, duration):
        self.duration = duration
        return self

    def with_color(self, color):
        self.color = color
        return self

    def describe(self):
        return (f"{self.name}: {self.effect}, сила {self.strength}, "
                f"{self.duration} мин, цвет {self.color}")
