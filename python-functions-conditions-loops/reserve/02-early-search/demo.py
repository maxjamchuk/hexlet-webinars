def has_exclamation(text):
    for char in text:
        if char == "!":
            return True
    return False


print("Есть восклицание:", has_exclamation("Да! Нет!!"))
print("Без восклицаний:", has_exclamation("Привет"))
print("Пустая строка:", has_exclamation(""))
