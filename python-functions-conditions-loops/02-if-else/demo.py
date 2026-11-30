def get_length_status(text, limit):
    if len(text) <= limit:
        status = "Допустимая длина"
    else:
        status = "Слишком длинное"
    return status


print("20 <= 20:", 20 <= 20)
print("21 <= 20:", 21 <= 20)
print("7 символов:", get_length_status("Привет!", 20))
print("20 символов:", get_length_status("12345678901234567890", 20))
print("21 символ:", get_length_status("123456789012345678901", 20))
