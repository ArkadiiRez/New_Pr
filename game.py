"""Угадай число. Запуск: python game.py"""

import random

secret = random.randint(1, 20)
print("Я загадал число от 1 до 20. У тебя 5 попыток.")

for attempt in range(1, 6):
    try:
        guess = int(input(f"Попытка {attempt}: "))
    except ValueError:
        print("Нужно целое число.")
        continue

    if guess == secret:
        print(f"Верно! Это {secret}.")
        break
    print("Больше." if guess < secret else "Меньше.")
else:
    print(f"Попытки кончились. Было {secret}.")