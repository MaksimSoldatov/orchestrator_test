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
    """Return ``a / b`` as a float.

    Note: this implementation does not guard against ``b == 0`` yet — one of
    the demo issues asks the agent to fix exactly that.
    """
    return a / b
