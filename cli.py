
# command line interface --------- CLI

from __future__ import annotations

from cal import add, div, mod, mult, pow, sqroot, sub
from history import append_entry, clear_history, load_history

Binary_ops = {
    "+": add,
    "-": sub,
    "*": mult,
    "/": div,
    "%": mod,
    "**": pow,
}


def main() -> None:
    print("PYTHON CALCULATOR (Commands: +, -, *, /, %, **, sqrt, history, clear, quit)")

    while True:
        op = input("Operation: ").strip().lower()
        if op == "quit":
            break

        if op == "history":
            entries = load_history()
            if not entries:
                print("No history yet.")
            else:
                for i, entry in enumerate(entries, start=1):
                    print(f"{i}. {entry['expression']} = {entry['result']}")
            continue

        if op == "clear":
            clear_history()
            print("History cleared.")
            continue

        if op == "sqrt":
            try:
                a = float(input("Number: "))
                result = sqroot(a)
            except ValueError as exc:
                print(f"Error: {exc}")
            else:
                expr = f"sqrt({a})"
                append_entry(expr, result)
                print(f"Result: {result}")
            continue

        if op not in Binary_ops:
            print("Unsupported Operation.")
            continue

        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = Binary_ops[op](a, b)
        except ValueError:
            print("Please enter valid numbers.")
        except ZeroDivisionError as exc:
            print(f"Error: {exc}")
        else:
            expr = f"{a} {op} {b}"
            append_entry(expr, result)
            print(f"Result: {result}")


if __name__ == "__main__":
    main()