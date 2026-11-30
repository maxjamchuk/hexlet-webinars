def get_length_status(text, limit):
    if text == "":
        status = "Пустое сообщение"
    elif len(text) >= limit:
        status = "Слишком длинное"
    else:
        status = "Допустимая длина"
    return status


print("Статус:", get_length_status("12345678901234567890", 20))
