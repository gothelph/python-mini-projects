"""Список задач с локальным хранением в JSON."""

import argparse
import json
from pathlib import Path

DATA = Path(__file__).with_name("tasks.json")


def load_tasks() -> list[dict]:
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


def save_tasks(tasks: list[dict]) -> None:
    temporary = DATA.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    temporary.replace(DATA)


def main() -> None:
    parser = argparse.ArgumentParser(description="Локальный список задач")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="добавить задачу")
    add.add_argument("title", metavar="ТЕКСТ")
    commands.add_parser("list", help="показать задачи")
    done = commands.add_parser("done", help="отметить задачу выполненной")
    done.add_argument("id", type=int, metavar="НОМЕР")
    args = parser.parse_args()

    if args.command == "add" and not args.title.strip():
        parser.error("Введите непустой текст задачи.")

    try:
        tasks = load_tasks()
        if args.command == "add":
            task_id = max((task["id"] for task in tasks), default=0) + 1
            tasks.append({"id": task_id, "title": args.title.strip(), "done": False})
            save_tasks(tasks)
            print(f"Добавлена задача №{task_id}.")
        elif args.command == "list":
            for task in tasks:
                mark = "x" if task["done"] else " "
                print(f'{task["id"]}. [{mark}] {task["title"]}')
            if not tasks:
                print("Задач пока нет.")
        else:
            task = next((item for item in tasks if item["id"] == args.id), None)
            if task is None:
                parser.error(f"Задача №{args.id} не найдена.")
            task["done"] = True
            save_tasks(tasks)
            print(f"Задача №{args.id} выполнена.")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(1, f"Не удалось прочитать или сохранить список: {exc}\n")


if __name__ == "__main__":
    main()
