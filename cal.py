
#### core arithmetic functions for the calculator -------

from __future__ import annotations

import math

def add(a: float,b: float) -> float:
    #### addition ----
    return a + b


def sub(a: float,b: float) -> float:
    #### subtraction ----------
    return a - b 

def mult(a: float,b: float) -> float:
    #### multiplication ------
    return a*b

def div(a: float,b: float) -> float:
    ## raising some errors ----
    if b == 0:
        raise ZeroDivisionError("cannot divide it by the zero..!")

    return a/b

def pow(a: float,b: float) -> float:
    return a ** b 

    #return a^b

def mod(a: float,b: float) -> float:
    # remainder of the number divided by the b.
    if b == 0:
        raise ZeroDivisionError("Cannot compute modulo with zero divisor.")
    return a % b

def sqroot(a: float) -> float:
    # non-negative number
    if a < 0:
        raise ValueError("Cannot perform the square root with the negative numbers.!")
    return math.sqrt(a)

import math


def factorial(n: int | float) -> int:
    if isinstance(n, bool) or not isinstance(n, (int, float)):
        raise ValueError("Factorial requires a numeric value.")
    if isinstance(n, float) and not n.is_integer():
        raise ValueError("Factorial requires a whole number.")
    value = int(n)
    if value < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(value)


def percent_of(percent: float, value: float) -> float:
    return (percent / 100.0) * value


def percent_change(old_value: float, new_value: float) -> float:
    if old_value == 0:
        raise ZeroDivisionError("Percentage change is undefined when old value is 0.")
    return ((new_value - old_value) / old_value) * 100.0


def log10_val(x: float) -> float:
    if x <= 0:
        raise ValueError("Base-10 logarithm requires a positive number.")
    return math.log10(x)


def ln_val(x: float) -> float:
    if x <= 0:
        raise ValueError("Natural logarithm requires a positive number.")
    return math.log(x)