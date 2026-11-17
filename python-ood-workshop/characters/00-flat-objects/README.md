# 00 — Обычные объекты

У `Character` есть ID, имя и две координаты, но нет `__eq__`. Два экземпляра с одинаковым ID по умолчанию не равны: сравниваются объекты в памяти. Координаты как кортежи равны по значениям. Это намеренная отправная точка.

```bash
python characters/00-flat-objects/demo.py
python -m unittest discover -s characters/00-flat-objects -p "test_*.py" -v
```

Вывод: `False` для объектов и `True` для кортежей.
Следующий шаг: [сущность и значение](../01-identity-and-values/README.md).
