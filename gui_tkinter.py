######## Graphical user interface for the calculator using tkinter

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from cal import ( 
    add, div, factorial, ln_val, log10_val, mod, mult, percent_change, percent_of, pow, sqroot, sub,
)
from history import append_entry, clear_history, load_history

OPS = {
    "+": add,
    "-": sub,
    "*": mult,
    "/": div,   
    "%": mod,
    "**": pow,
    "%of": percent_of,
    "%chg": percent_change,
}

UNARY_GUI_OPS = {
    "sqrt": (sqroot, lambda v: f"sqrt({v})"),
    "n!": (factorial, lambda v: f"fact({v})"),
    "log10": (log10_val, lambda v: f"log10({v})"),
    "ln": (ln_val, lambda v: f"ln({v})"),
}


class CalculatorGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculator")
        self.root.resizable(False, False)

        self.first_num: float | None = None
        self.pending_op: str | None = None
        self.reset_next = False

        self.expr_var = tk.StringVar(value="")
        tk.Label(root, textvariable=self.expr_var, anchor="e", fg="#555", font=("Arial", 11)).pack(
            fill="x", padx=12, pady=(10, 0)
        )

        self.display_var = tk.StringVar(value="0")
        entry = tk.Entry(root, textvariable=self.display_var, font=("Arial", 20), justify="right", width=22)
        entry.pack(fill="x", padx=12, pady=(2, 10))
        entry.bind("<Return>", lambda _e: self.calculate())

        grid = tk.Frame(root)
        grid.pack(padx=12, pady=(0, 8))

        buttons = [
            ("C", self.clear_display),
            ("n!", lambda: self.run_unary("n!")),
            ("log10", lambda: self.run_unary("log10")),
            ("ln", lambda: self.run_unary("ln")),
            ("sqrt", lambda: self.run_unary("sqrt")),
            ("%of", lambda: self.set_op("%of")),
            ("%chg", lambda: self.set_op("%chg")),
            ("**", lambda: self.set_op("**")),
            ("7", lambda: self.append_digit("7")),
            ("8", lambda: self.append_digit("8")),
            ("9", lambda: self.append_digit("9")),
            ("/", lambda: self.set_op("/")),
            ("4", lambda: self.append_digit("4")),
            ("5", lambda: self.append_digit("5")),
            ("6", lambda: self.append_digit("6")),
            ("*", lambda: self.set_op("*")),
            ("1", lambda: self.append_digit("1")),
            ("2", lambda: self.append_digit("2")),
            ("3", lambda: self.append_digit("3")),
            ("-", lambda: self.set_op("-")),
            ("0", lambda: self.append_digit("0")),
            (".", lambda: self.append_digit(".")),
            ("=", self.calculate),
            ("+", lambda: self.set_op("+")),
        ]

        for idx, (label, cmd) in enumerate(buttons):
            r, c = divmod(idx, 4)
            tk.Button(grid, text=label, width=7, height=2, command=cmd).grid(row=r, column=c, padx=3, pady=3)

        hist_bar = tk.Frame(root)
        hist_bar.pack(fill="x", padx=12, pady=(0, 12))
        tk.Button(hist_bar, text="History", command=self.show_history).pack(side="left", expand=True, fill="x", padx=(0, 3))
        tk.Button(hist_bar, text="Clear History", command=self.clear_hist).pack(side="left", expand=True, fill="x", padx=(3, 0))

    def append_digit(self, ch: str) -> None:
        current = self.display_var.get()
        if self.reset_next or current == "0":
            current = ""
            self.reset_next = False
        if ch == "." and "." in current:
            return
        self.display_var.set("0." if ch == "." and not current else current + ch)

    def clear_display(self) -> None:
        self.first_num = None
        self.pending_op = None
        self.reset_next = False
        self.expr_var.set("")
        self.display_var.set("0")

    def _read_value(self) -> float:
        return float(self.display_var.get().strip())

    def set_op(self, op: str) -> None:
        try:
            self.first_num = self._read_value()
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid number first.")
            return
        self.pending_op = op
        self.reset_next = True
        self.expr_var.set(f"{self.first_num} {op}")

    def run_unary(self, label: str) -> None:
        fn, fmt = UNARY_GUI_OPS[label]
        try:
            val = self._read_value()
            result = fn(val)
        except ValueError as exc:
            messagebox.showerror("Math Error", str(exc))
            return

        expr = fmt(val)
        append_entry(expr, result)
        self.expr_var.set(f"{expr} =")
        self.display_var.set(str(result))
        self.first_num = None
        self.pending_op = None
        self.reset_next = True

    def calculate(self) -> None:
        if self.first_num is None or self.pending_op is None:
            return
        try:
            second = self._read_value()
            result = OPS[self.pending_op](self.first_num, second)
        except (ValueError, ZeroDivisionError) as exc:
            messagebox.showerror("Error", str(exc))
            self.clear_display()
            return

        if self.pending_op == "%of":
            expr = f"{self.first_num}% of {second}"
        elif self.pending_op == "%chg":
            expr = f"pct_chg({self.first_num} -> {second})"
        else:
            expr = f"{self.first_num} {self.pending_op} {second}"

        append_entry(expr, result)
        self.expr_var.set(f"{expr} =")
        self.display_var.set(str(result))
        self.first_num = None
        self.pending_op = None
        self.reset_next = True

    def show_history(self) -> None:
        entries = load_history()
        text = "\n".join(f"{e['expression']} = {e['result']}" for e in entries) or "No history yet."
        messagebox.showinfo("Calculation History", text)

    def clear_hist(self) -> None:
        clear_history()
        messagebox.showinfo("History", "History cleared.")


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorGUI(root)
    root.mainloop()