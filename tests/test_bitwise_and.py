import pytest
from number import Number
from functions import and_nums


def test_and_integers():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)

    # 15 & 15 = 15
    res = and_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 15


def test_and_integers_2():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(2)
    second.add_digit(8)

    # 15 & 28 = 12
    res = and_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 12
