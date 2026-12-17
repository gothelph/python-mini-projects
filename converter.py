"""Конвертер длины, массы и температуры."""

import argparse
from math import isfinite

LENGTH = {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "in": 0.0254, "ft": 0.3048}
MASS = {"g": 0.001, "kg": 1, "lb": 0.45359237}
TEMPERATURE = ("c", "f", "k")
UNITS = (*LENGTH, *MASS, *TEMPERATURE)


def convert(value: float, source: str, target: str) -> float:
    for factors in (LENGTH, MASS):
        if source in factors and target in factors:
            return value * factors[source] / factors[target]

    if source in TEMPERATURE and target in TEMPERATURE:
        if source == "f":
            celsius = (value - 32) * 5 / 9
        elif source == "k":
            celsius = value - 273.15
        else:
            celsius = value
        if celsius < -273.15:
            raise ValueError("Температура ниже абсолютного нуля.")
        if target == "f":
            return celsius * 9 / 5 + 32
        if target == "k":
            return celsius + 273.15
        return celsius

    raise ValueError("Единицы должны относиться к одной величине.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер длины, массы и температуры")
    parser.add_argument("value", metavar="ЧИСЛО", type=lambda text: float(text.replace(",", ".")))
    parser.add_argument("source", type=str.lower, choices=UNITS)
    parser.add_argument("target", type=str.lower, choices=UNITS)
    args = parser.parse_args()

    if not isfinite(args.value):
        parser.error("Введите конечное число.")
    try:
        result = convert(args.value, args.source, args.target)
    except ValueError as exc:
        parser.error(str(exc))
    if not isfinite(result):
        parser.error("Результат слишком велик.")
    print(f"{result:.10g} {args.target}")


if __name__ == "__main__":
    main()
