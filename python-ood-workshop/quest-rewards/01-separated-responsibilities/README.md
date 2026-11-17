# 01 — Разделение ответственности

Чистые функции `calculate_reward()` и `format_reward()` отвечают за расчёт и текст. `RewardHistory` хранит записи в памяти, `QuestService` координирует их, а `demo.py` печатает результат. Вывод прежний, отдельные обязанности проще менять и проверять. Не каждой функции нужен класс.

```bash
python quest-rewards/01-separated-responsibilities/demo.py
python -m unittest discover -s quest-rewards/01-separated-responsibilities -p "test_*.py" -v
```

Вывод: `Квест «Поймать гоблина»: 300 монет` и `История: 1 запись`.
