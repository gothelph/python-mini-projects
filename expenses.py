"""Учёт расходов в рублях с записью в CSV."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA = Path(__file__).with_name("expenses.csv")
FIELDS = ("date", "category", "amount")


def positive_amount(value: str) -> Decimal:
    try:
        amount = Decimal(value.replace(",", "."))
        if amount.is_finite() and amount > 0:
            rounded = amount.quantize(Decimal("0.01"))
            if amount == rounded:
                return rounded
    except InvalidOperation:
        pass
    raise argparse.ArgumentTypeError("Введите сумму больше нуля, до двух знаков после запятой.")


def add_expense(category: str, amount: Decimal) -> None:
    with DATA.open("a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow({"date": date.today().isoformat(), "category": category, "amount": amount})


def totals_by_category() -> dict[str, Decimal]:
    totals: dict[str, Decimal] = {}
    if DATA.exists():
        with DATA.open(encoding="utf-8", newline="") as file:
            for row in csv.DictReader(file):
                category = row["category"]
                totals[category] = totals.get(category, Decimal("0")) + Decimal(row["amount"])
    return totals


def main() -> None:
    parser = argparse.ArgumentParser(description="Трекер расходов в рублях")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="записать расход")
    add.add_argument("amount", type=positive_amount, metavar="СУММА")
    add.add_argument("category", metavar="КАТЕГОРИЯ")
    commands.add_parser("summary", help="показать расходы по категориям")
    args = parser.parse_args()

    try:
        if args.command == "add":
            category = args.category.strip().casefold()
            if not category:
                parser.error("Введите непустую категорию.")
            add_expense(category, args.amount)
            print(f"Записано: {category} — {args.amount:.2f} руб.")
        else:
            totals = totals_by_category()
            if not totals:
                print("Расходов пока нет.")
                return
            for category, amount in sorted(totals.items()):
                print(f"{category}: {amount:.2f} руб.")
            print(f"Итого: {sum(totals.values()):.2f} руб.")
    except (OSError, ValueError, csv.Error, InvalidOperation, KeyError) as exc:
        parser.exit(1, f"Не удалось прочитать или сохранить расходы: {exc}\n")


if __name__ == "__main__":
    main()
