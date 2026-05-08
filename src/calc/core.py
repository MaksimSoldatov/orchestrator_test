"""Core arithmetic primitives."""

from __future__ import annotations

Number = int | float


def add(a: Number, b: Number) -> Number:
    return a + b


def subtract(a: Number, b: Number) -> Number:
    return a - b


def multiply(a: Number, b: Number) -> Number:
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return ``a / b`` as a float."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b
