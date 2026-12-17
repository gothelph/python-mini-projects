"""Игра «Угадай число»."""

import random

LOWER, UPPER = 1, 100


def play(secret: int) -> None:
    print(f"Я загадал число от {LOWER} до {UPPER}. Для выхода введите q.")
    attempts = 0
    while True:
        value = input("Ваш вариант: ").strip()
        if value.lower() == "q":
            print(f"Загаданное число: {secret}.")
            return
        try:
            guess = int(value)
        except ValueError:
            print("Введите целое число.")
            continue
        if not LOWER <= guess <= UPPER:
            print(f"Число должно быть от {LOWER} до {UPPER}.")
            continue

        attempts += 1
        if guess == secret:
            print(f"Угадали! Попыток: {attempts}.")
            return
        print("Загаданное число больше." if guess < secret else "Загаданное число меньше.")


if __name__ == "__main__":
    try:
        play(random.randint(LOWER, UPPER))
    except (EOFError, KeyboardInterrupt):
        print("\nИгра завершена.")
