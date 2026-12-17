"""Пять вопросов о Python с подсчётом правильных ответов."""

QUESTIONS = (
    ("Как найти длину списка?", ("len", "size", "count"), 1),
    ("С какого индекса начинается список?", ("1", "0", "-1"), 2),
    ("Как начинается однострочный комментарий?", ("//", "--", "#"), 3),
    ("Какое значение вернёт 7 // 2?", ("3", "3.5", "4"), 1),
    ("Как объявить функцию?", ("func", "def", "fn"), 2),
)


def main() -> None:
    score = 0
    print("Викторина по Python. Вводите номер ответа.")
    for index, (question, options, answer) in enumerate(QUESTIONS, start=1):
        print(f"\n{index}. {question}")
        for number, option in enumerate(options, start=1):
            print(f"   {number}) {option}")

        choices = {str(number) for number in range(1, len(options) + 1)}
        while (choice := input("Ответ: ").strip()) not in choices:
            print(f"Введите число от 1 до {len(options)}.")

        if int(choice) == answer:
            score += 1
            print("Верно!")
        else:
            print(f"Правильный ответ: {options[answer - 1]}.")
    print(f"\nРезультат: {score} из {len(QUESTIONS)}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВикторина завершена.")
