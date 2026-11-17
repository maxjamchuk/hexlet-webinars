# 01 — Fluent Interface

Методы `with_*` меняют текущий `Potion` и возвращают `self`, поэтому их можно вызывать цепочкой. Это способ сделать интерфейс вызовов удобнее. Готовый объект здесь не отделён от настройки: сама цепочка ещё не делает код Builder.

```bash
python potions/01-fluent-interface/demo.py
python -m unittest discover -s potions/01-fluent-interface -p "test_*.py" -v
```

Вывод: `Бодрячок: скорость, сила 3, 10 мин, цвет фиолетовый`.
Следующий шаг: [Builder](../02-builder/README.md).
