# Полный ожидаемый вывод

Все команды выполняются из каталога `python-functions-conditions-loops`. Для каждого скрипта ожидаются код завершения **0** и пустой stderr. Блоки ниже содержат полный stdout. В отчёте стадии 05 после каждого из четырёх отчётов есть пустая строка, включая последний: поэтому перед закрывающей строкой блока вывода тоже оставлена пустая строка.

## `00-call-results/demo.py`

Команда: `python 00-call-results/demo.py`. Код: 0. stdout:

```text
Сообщение: Привет!
Длина: 7
Лимит: 20
Остаток: 13
```

## `01-own-function/demo.py`

Команда: `python 01-own-function/demo.py`. Код: 0. stdout:

```text
Остаток для первого сообщения: 13
Остаток для второго сообщения: 11
Остаток при лимите 10: 3
```

## `examples/01-print-vs-return.py`

Команда: `python examples/01-print-vs-return.py`. Код: 0. stdout:

```text
Функция с print:
13
Сохранённое значение: None
Функция с return:
Сохранённое значение: 13
```

## `02-if-else/demo.py`

Команда: `python 02-if-else/demo.py`. Код: 0. stdout:

```text
20 <= 20: True
21 <= 20: False
7 символов: Допустимая длина
20 символов: Допустимая длина
21 символ: Слишком длинное
```

## `03-elif-empty/demo.py`

Команда: `python 03-elif-empty/demo.py`. Код: 0. stdout:

```text
Пустая строка: Пустое сообщение
20 символов: Допустимая длина
21 символ: Слишком длинное
```

## `04-for-counter/demo.py`

Команда: `python 04-for-counter/demo.py`. Код: 0. stdout:

```text
Восклицательных знаков: 3
Без восклицаний: 0
Пустая строка: 0
```

## `examples/02-while-counter.py`

Команда: `python examples/02-while-counter.py`. Код: 0. stdout:

```text
1
2
3
Готово!
```

## `examples/03-for-range.py`

Команда: `python examples/03-for-range.py`. Код: 0. stdout:

```text
1
2
3
Готово!
```

## `05-message-report/demo.py`

Команда: `python 05-message-report/demo.py`. Код: 0. stdout:

```text
Сообщение: [Да! Нет!!]
Длина: 9
Лимит: 20
Остаток: 11
Статус: Допустимая длина
Восклицательных знаков: 3

Сообщение: []
Длина: 0
Лимит: 20
Остаток: 20
Статус: Пустое сообщение
Восклицательных знаков: 0

Сообщение: [12345678901234567890]
Длина: 20
Лимит: 20
Остаток: 0
Статус: Допустимая длина
Восклицательных знаков: 0

Сообщение: [123456789012345678901]
Длина: 21
Лимит: 20
Остаток: -1
Статус: Слишком длинное
Восклицательных знаков: 0

```

## `exercises/01-boundary/buggy.py`

Команда: `python exercises/01-boundary/buggy.py`. Код: 0. stdout — намеренно неверный результат:

```text
Статус: Слишком длинное
```

## `exercises/01-boundary/solution.py`

Команда: `python exercises/01-boundary/solution.py`. Код: 0. stdout:

```text
Статус: Допустимая длина
```

## `exercises/02-return-in-loop/buggy.py`

Команда: `python exercises/02-return-in-loop/buggy.py`. Код: 0. stdout — намеренно неверный результат:

```text
Восклицательных знаков: 0
```

## `exercises/02-return-in-loop/solution.py`

Команда: `python exercises/02-return-in-loop/solution.py`. Код: 0. stdout:

```text
Восклицательных знаков: 3
```

## `reserve/01-default-parameter/demo.py`

Команда: `python reserve/01-default-parameter/demo.py`. Код: 0. stdout:

```text
Стандартный лимит: 13
Лимит 10: 3
```

## `reserve/02-early-search/demo.py`

Команда: `python reserve/02-early-search/demo.py`. Код: 0. stdout:

```text
Есть восклицание: True
Без восклицаний: False
Пустая строка: False
```
