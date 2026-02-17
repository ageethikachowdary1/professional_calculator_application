from __future__ import annotations

from app.calculation.factory import CalculationFactory
from app.calculator.history import History


HELP_TEXT = """
Commands:
  +  -  *  /   Perform arithmetic
  help         Show this help message
  history      Show calculations from this session
  exit         Exit the program

Examples:
  Operation: +
  First number: 4
  Second number: 5
"""


def read_operation() -> str:
    return input("Operation (+, -, *, /) or command (help/history/exit): ").strip().lower()


def read_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid number. Please enter a numeric value (example: 3 or 3.5).")


def run_repl() -> None:
    history = History()
    print("Professional CLI Calculator")
    print("Type 'help' to see available commands.\n")

    while True:
        op = read_operation()

        if op in {"exit", "quit"}:
            print("Goodbye!")
            break

        if op == "help":
            print(HELP_TEXT)
            continue

        if op == "history":
            lines = history.lines()
            if not lines:
                print("(history is empty)")
            else:
                for line in lines:
                    print(line)
            continue

        if op not in {"+", "-", "*", "/"}:
            print("Invalid operation. Type 'help' for options.")
            continue

        a = read_number("First number: ")
        b = read_number("Second number: ")

        if op == "/" and b == 0:
            print("Error: Cannot divide by zero.")
            continue

        try:
            calc = CalculationFactory.create(op, a, b)
            result = calc.result()
            history.add(calc)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error: {e}")
