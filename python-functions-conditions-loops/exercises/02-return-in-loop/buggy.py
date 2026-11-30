def count_exclamations(text):
    count = 0
    for char in text:
        if char == "!":
            count += 1
        return count


print("Восклицательных знаков:", count_exclamations("Да! Нет!!"))
