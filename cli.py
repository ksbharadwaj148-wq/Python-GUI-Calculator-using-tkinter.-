

# command line interface --------- CLI

from __future__ import annotations

from cal import (
    add, div, factorial, ln_val, log10_val, mod, mult, percent_change, percent_of, pow, sqroot, sub,
)
from history import append_entry, clear_history, load_history

Binary_ops = {
    "+": (add, lambda a, b, op: f"{a} {op} {b}"),
    "-": (sub, lambda a, b, op: f"{a} {op} {b}"),
    "*": (mult, lambda a, b, op: f"{a} {op} {b}"),
    "/": (div, lambda a, b, op: f"{a} {op} {b}"),
    "%": (mod, lambda a, b, op: f"{a} {op} {b}"),
    "**": (pow, lambda a, b, op: f"{a} {op} {b}"),
    "pct_of": (percent_of, lambda a, b, op: f"{a}% of {b}"),
    "pct_chg": (percent_change, lambda a, b, op: f"pct_chg({a} -> {b})"),
}

Unary_ops = {
    "sqrt": (sqroot, lambda a: f"sqrt({a})"),
    "fact": (factorial, lambda a: f"fact({a})"),
    "log10": (log10_val, lambda a: f"log10({a})"),
    "ln": (ln_val, lambda a: f"ln({a})"),
}


def main() -> None:
    print(
        "PYTHON CALCULATOR (Commands: +, -, *, /, %, **, pct_of, pct_chg, "
        "sqrt, fact, log10, ln, history, clear, quit)"
    )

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

        if op in Unary_ops:
            fn, fmt = Unary_ops[op]
            try:
                a = float(input("Number: "))
                result = fn(a)
            except ValueError as exc:
                print(f"Error: {exc}")
            else:
                expr = fmt(a)
                append_entry(expr, result)
                print(f"Result: {result}")
            continue

        if op not in Binary_ops:
            print("Unsupported Operation.")
            continue

        fn, fmt = Binary_ops[op]
        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = fn(a, b)
        except ValueError:
            print("Please enter valid numbers.")
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")
        else:
            expr = fmt(a, b, op)
            append_entry(expr, result)
            print(f"Result: {result}")


if __name__ == "__main__":
    main()