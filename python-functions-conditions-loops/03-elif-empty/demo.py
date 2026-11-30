def get_length_status(text, limit):
    if text == "":
        status = "Пустое сообщение"
    elif len(text) > limit:
        status = "Слишком длинное"
    else:
        status = "Допустимая длина"
    return status


print("Пустая строка:", get_length_status("", 20))
print("20 символов:", get_length_status("12345678901234567890", 20))
print("21 символ:", get_length_status("123456789012345678901", 20))
