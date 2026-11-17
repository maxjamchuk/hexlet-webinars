# 01 — Сущность и объект-значение

`Position` равен другой позиции по координатам и неизменяем. `Character` — сущность: его логическая идентичность задана `character_id`, не именем и не адресом памяти. `==` и `is` отвечают на разные вопросы.

```bash
python characters/01-identity-and-values/demo.py
python -m unittest discover -s characters/01-identity-and-values -p "test_*.py" -v
```

Вывод: равные координаты, неравные Бобы с разными ID, равная копия с тем же ID и разные объекты в памяти.
Бонус: [композиция](../02-composition/README.md).
