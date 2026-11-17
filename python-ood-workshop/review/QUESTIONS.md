# Мини-ревью: вопросы в чат

Фрагменты независимы. Достаточно короткого ответа; запускать их не нужно.

## 1. Слишком много обязанностей

```python
class LunchOrder:
    def __init__(self):
        self.completed = []

    def finish(self, dish, portions):
        price = portions * 120
        message = f"{dish}: {price} монет"
        print(message)
        self.completed.append((dish, price))
```

Какие действия можно вынести из `finish()`? Что разумно оставить классу?

## 2. Избыточный Builder

```python
class Badge:
    def __init__(self, name, color):
        self.name = name
        self.color = color


class BadgeBuilder:
    def __init__(self):
        self.name = None
        self.color = None

    def build(self):
        return Badge(self.name, self.color)
```

Нужен ли здесь Builder для двух обязательных полей? Какой вызов был бы проще?
