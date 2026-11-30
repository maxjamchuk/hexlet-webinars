def get_remaining(text, limit):
    remaining = limit - len(text)
    return remaining


def get_length_status(text, limit):
    if text == "":
        status = "Пустое сообщение"
    elif len(text) > limit:
        status = "Слишком длинное"
    else:
        status = "Допустимая длина"
    return status


def count_exclamations(text):
    count = 0
    for char in text:
        if char == "!":
            count += 1
    return count


def show_report(text, limit):
    print("Сообщение: [" + text + "]")
    print("Длина:", len(text))
    print("Лимит:", limit)
    print("Остаток:", get_remaining(text, limit))
    print("Статус:", get_length_status(text, limit))
    print("Восклицательных знаков:", count_exclamations(text))
    print()


show_report("Да! Нет!!", 20)
show_report("", 20)
show_report("12345678901234567890", 20)
show_report("123456789012345678901", 20)
