# 00 — Всё в одном классе

`QuestManager` рассчитывает награду, форматирует и печатает сообщение, хранит историю. Результат правильный, но изменение расчёта или текста отчёта затрагивает тот же класс. Это намеренная учебная проблема.

```bash
python quest-rewards/00-everything-in-one-class/demo.py
python -m unittest discover -s quest-rewards/00-everything-in-one-class -p "test_*.py" -v
```

Вывод: `Квест «Поймать гоблина»: 300 монет` и `История: 1 запись`.
Следующий шаг: [разделение ответственности](../01-separated-responsibilities/README.md).
