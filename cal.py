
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