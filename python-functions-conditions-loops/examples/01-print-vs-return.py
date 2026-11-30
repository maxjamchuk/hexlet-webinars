def print_remaining(text, limit):
    print(limit - len(text))


def get_remaining(text, limit):
    return limit - len(text)


print("Функция с print:")
printed_result = print_remaining("Привет!", 20)
print("Сохранённое значение:", printed_result)
print("Функция с return:")
returned_result = get_remaining("Привет!", 20)
print("Сохранённое значение:", returned_result)
