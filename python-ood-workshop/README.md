# Python: Объектно-ориентированный дизайн

Учебный проект для студентов 2-го модуля Hexlet. За 90 минут и 30 минут бонуса четыре независимых примера показывают конфигурацию объектов, сущности и объекты-значения, Fluent Interface, Builder и разделение ответственности. Все примеры небольшие, запускаются без ввода и сторонних сервисов.

## Требования и быстрый старт

Нужен Python 3.12 или новее; зависимости — только стандартная библиотека. Команды ниже выполняются из каталога `python-ood-workshop`. `uv` не требуется.

```bash
python --version
python zombie-alert/00-hardcoded/demo.py
python tools/smoke_check.py
```

Smoke-check запускает 11 демо и 11 наборов `unittest` в отдельных процессах, сравнивает полный stdout с ожидаемым и возвращает ненулевой код при ошибке. Для отдельной стадии:

```bash
python -m unittest discover -s potions/02-builder -p "test_*.py" -v
```

## Карта стадий

| Пример | Стадия | Идея | Маршрут |
|---|---|---|---|
| Зомби | [00-hardcoded](zombie-alert/00-hardcoded/) | Порог и радиус в коде | основной |
| Зомби | [01-configured](zombie-alert/01-configured/) | Конфигурация в конструкторе | основной |
| Зомби | [02-live-reconfiguration](zombie-alert/02-live-reconfiguration/) | Изменение настройки того же объекта | бонус |
| Персонажи | [00-flat-objects](characters/00-flat-objects/) | Обычные экземпляры и кортежи | основной |
| Персонажи | [01-identity-and-values](characters/01-identity-and-values/) | Сущность, значение, `==` и `is` | основной |
| Персонажи | [02-composition](characters/02-composition/) | Композиция и замена значения | бонус |
| Зелья | [00-long-constructor](potions/00-long-constructor/) | Позиционные аргументы | основной |
| Зелья | [01-fluent-interface](potions/01-fluent-interface/) | Методы возвращают `self` | основной |
| Зелья | [02-builder](potions/02-builder/) | Сборщик создаёт отдельный продукт | основной |
| Квесты | [00-everything-in-one-class](quest-rewards/00-everything-in-one-class/) | Много обязанностей одного класса | основной |
| Квесты | [01-separated-responsibilities](quest-rewards/01-separated-responsibilities/) | Функции, история и координация | основной |

## Маршрут вебинара

| Минуты | Блок |
|---|---|
| 00–10 | Введение без запуска кода |
| 10–27 | Zombie Alarm, 00–01 |
| 27–47 | Characters, 00–01 |
| 47–69 | Potions, 00–02 |
| 69–85 | Quest Rewards, 00–01 |
| 85–90 | Итоги |
| 90–105 | Бонус: Zombie Alarm, 02 |
| 105–115 | Бонус: Characters, 02 |
| 115–120 | Бонус: мини-ревью |

Интервалы включают объяснения, обсуждение и вопросы, а не только запуск кода.

## Команды демонстраций

```bash
python zombie-alert/00-hardcoded/demo.py
python zombie-alert/01-configured/demo.py
python characters/00-flat-objects/demo.py
python characters/01-identity-and-values/demo.py
python potions/00-long-constructor/demo.py
python potions/01-fluent-interface/demo.py
python potions/02-builder/demo.py
python quest-rewards/00-everything-in-one-class/demo.py
python quest-rewards/01-separated-responsibilities/demo.py
```

Бонус:

```bash
python zombie-alert/02-live-reconfiguration/demo.py
python characters/02-composition/demo.py
```

Первые стадии намеренно неудобны в аспекте дизайна, но работают правильно: контраст позволяет обсудить, какая задача решается следующим шагом. Это не означает, что длинный конструктор всегда плох. Для простой модели конструктор с именованными аргументами может быть лучше Builder. Fluent Interface касается формы вызовов; Builder отделяет сборку от готового продукта.

Материалы: [сценарий демонстрации](DEMO.md), [упражнения](PRACTICE.md), [решения](SOLUTIONS.md), [вопросы мини-ревью](review/QUESTIONS.md), [ответы мини-ревью](review/ANSWERS.md).
