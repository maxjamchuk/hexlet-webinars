# Возможные решения

Фрагменты запускайте из соответствующего каталога стадии: `cd zombie-alert/01-configured`, затем `python` или сохранённый файл. Для остальных упражнений перейдите в указанный каталог.

## 1. Порог зомби

```python
from model import ZombieAlarm

first = ZombieAlarm("Север", 3, 100)
second = ZombieAlarm("Юг", 8, 100)
assert "ТРЕВОГА" in first.check(3)
assert "спокойно" in second.check(3)
```

Граница включена: `count >= threshold`. `bool` является подклассом `int`, но это не осмысленный порог; проверка `type(value) is int` исключает его.

## 2. Равенство персонажей

```python
from model import Character, Position

first = Character(42, "Боб", Position(1, 2))
second = Character(42, "Роб", Position(3, 4))
assert first == second
assert first is not second
assert first.position != second.position
```

Один ID даёт равенство сущностей, несмотря на разные имена и позиции. `is` проверяет именно один объект в памяти; позиции сравниваются по координатам.

## 3. Цепочка зелья

```python
from model import Potion

potion = Potion("Чай")
result = potion.with_effect("сон")
assert result is potion
potion.with_strength(2).with_duration(5).with_color("зелёный")
assert potion.describe() == "Чай: сон, сила 2, 5 мин, цвет зелёный"
```

Цепочка возможна потому, что каждый `with_*` возвращает `self`.

## 4. Сборщик зелья

```python
from model import PotionBuilder

builder = (PotionBuilder("Чай").with_effect("сон")
           .with_strength(2).with_duration(5))
first = builder.build()
assert first.color == "прозрачный"
second = builder.with_color("зелёный").build()
assert first.color == "прозрачный"
assert second.color == "зелёный"
try:
    builder.with_strength(6).build()
except ValueError:
    pass
else:
    raise AssertionError("Ожидали ValueError")
```

`build()` создаёт отдельный неизменяемый продукт. Некорректная сила обнаруживается при сборке.

## 5. Награда за квест

```python
from model import QuestService, RewardHistory, calculate_reward, format_reward

assert calculate_reward(4) == 400
assert format_reward("Спасти курицу", 400) == "Квест «Спасти курицу»: 400 монет"
history = RewardHistory()
message = QuestService(history).complete("Спасти курицу", 4)
assert message == "Квест «Спасти курицу»: 400 монет"
assert history.entries == [("Спасти курицу", 400)]
```

Расчёт и формат проверяются отдельно, затем проверяется координация и история.
