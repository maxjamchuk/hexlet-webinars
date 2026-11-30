def get_remaining(text, limit=20):
    remaining = limit - len(text)
    return remaining


print("Стандартный лимит:", get_remaining("Привет!"))
print("Лимит 10:", get_remaining("Привет!", 10))
