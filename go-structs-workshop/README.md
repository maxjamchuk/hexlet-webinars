# Основы Go: Структуры в Go

Учебный проект для воркшопа Hexlet первого модуля. За основной маршрут из десяти независимых программ магазин проходит путь от отдельных переменных до структур, копирования, указателей, методов, конструктора, коллекций и JSON. Три резервные программы показывают дополнительные особенности. Примеры рассчитаны на студентов, изучающих Go, и на преподавателя, который уверенно работает с Python, но только начинает работать с Go.

Каждый каталог — самостоятельная программа `package main`. Файлы соседних стадий не импортируются. Демонстрационные значения фиксированы; каждый запуск даёт одинаковый вывод.

## Подготовка

Нужен Go 1.26 или новее. Для проверки рекомендуется Go 1.27.3. Проверьте установку:

```bash
go version
```

Из корня репозитория перейдите в каталог проекта:

```bash
cd go-structs-workshop
```

Дальнейшие команды выполняются из `go-structs-workshop/`. Зависимостей, кроме стандартной библиотеки, нет.

## Маршрут

| Маршрут | Стадия | Тема | Команда |
|---|---|---|---|
| Основной | `00-variables` | Разрозненные переменные | `go run ./00-variables` |
| Основной | `01-first-struct` | Структура и поля | `go run ./01-first-struct` |
| Основной | `02-zero-values` | Нулевые значения | `go run ./02-zero-values` |
| Основной | `03-copying` | Копирование при присваивании | `go run ./03-copying` |
| Основной | `04-pointers` | Указатель в аргументе функции | `go run ./04-pointers` |
| Основной | `05-value-receiver` | Метод со значением-получателем | `go run ./05-value-receiver` |
| Основной | `06-pointer-receiver` | Метод с указателем-получателем | `go run ./06-pointer-receiver` |
| Основной | `07-constructor` | Функция-конструктор | `go run ./07-constructor` |
| Основной | `08-collections` | Срез и карта структур | `go run ./08-collections` |
| Основной | `09-json` | JSON и теги полей | `go run ./09-json` |
| Резерв | `10-range-copy` | Копия элемента в `range` | `go run ./10-range-copy` |
| Резерв | `11-composition` | Именованное и встроенное поле | `go run ./11-composition` |
| Резерв | `12-comparison` | Сравнение структур | `go run ./12-comparison` |

Основной маршрут — стадии `00`–`09` для 90-минутного занятия. Стадии `10`–`12` полностью готовы для вопросов или самостоятельного изучения; они не нужны для прохождения основного маршрута.

В `06-pointer-receiver` изменение исходного значения — достаточная причина использовать pointer receiver в этом вводном примере. В Go бывают и другие причины, например стоимость копирования и согласованность набора методов; они остаются за рамками занятия.

## Точный вывод

Каждый блок ниже — полный stdout соответствующей команды, с переводом строки после последней строки. Те же данные лежат в `testdata/`.

### `00-variables`

```text
Product: Coffee, price=450, stock=10
```

### `01-first-struct`

```text
Product: Coffee, price=450, stock=10
After update: Coffee, stock=15
```

### `02-zero-values`

```text
Zero product: name="" price=0 stock=0
Partial product: name="Coffee" price=450 stock=0
```

### `03-copying`

```text
Original stock: 10
Copy stock: 3
```

### `04-pointers`

```text
Before: 10
After: 15
```

### `05-value-receiver`

```text
Label: Coffee (450 KZT)
Before: 10
After value receiver: 10
```

### `06-pointer-receiver`

```text
Before: 10
After pointer receiver: 15
```

### `07-constructor`

```text
Created: Coffee, stock=0
After restock: Coffee, stock=10
```

### `08-collections`

```text
Coffee: 10
Tea: 4
Lookup Tea: 4
```

### `09-json`

```text
{"name":"Coffee","price":450,"stock":10}
```

### `10-range-copy`

```text
Before: 10
After range copy: 10
After index update: 15
```

### `11-composition`

```text
Named: Kazakhstan
Embedded: Kazakhstan
```

### `12-comparison`

```text
Equal: true
After stock change: false
```

## Проверки

```bash
go fmt ./...
go vet ./...
go test ./...
go run ./tools/smoke_check.go
```

`smoke_check.go` последовательно запускает все 13 программ и сравнивает их stdout с `testdata/*.txt`. Он принимает различие только между окончаниями строк LF и CRLF. В случае ошибки он показывает ожидаемый и фактический вывод и завершается с ненулевым кодом.

## Если программа не запускается

| Симптом | Что проверить |
|---|---|
| `go` не найдена | Установите Go 1.26+ с [официальной страницы](https://go.dev/dl/) и откройте новый терминал; повторите `go version`. |
| `go.mod file not found` | Перейдите в `go-structs-workshop/` и выполняйте команды оттуда. |
| `package ... is not in std` или путь не найден | Проверьте точное имя стадии и префикс `./`, например `go run ./03-copying`. |
| Версия Go ниже 1.26 | Обновите Go; файл `go.mod` требует минимум 1.26. |
| Smoke-check показывает `[FAIL]` | Сравните напечатанные `expected` и `actual`; если меняли пример, обновляйте эталон только после проверки его смысла. |

## Официальная документация

- [A Tour of Go: Structs](https://go.dev/tour/moretypes/2) и [Pointers to structs](https://go.dev/tour/moretypes/4).
- [A Tour of Go: Methods](https://go.dev/tour/methods/1) и [Pointer receivers](https://go.dev/tour/methods/4).
- [Спецификация Go: Struct types](https://go.dev/ref/spec#Struct_types), [Comparison operators](https://go.dev/ref/spec#Comparison_operators).
- [Пакет `encoding/json`](https://pkg.go.dev/encoding/json).
