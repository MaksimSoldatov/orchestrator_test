import pytest

from calc import add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(9, 4) == 2.25


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="^division by zero$"):
        divide(1, 0)
