def get_remaining(text, limit):
    remaining = limit - len(text)
    return remaining


first_remaining = get_remaining("Привет!", 20)
print("Остаток для первого сообщения:", first_remaining)
print("Остаток для второго сообщения:", get_remaining("Да! Нет!!", 20))
print("Остаток при лимите 10:", get_remaining("Привет!", 10))
