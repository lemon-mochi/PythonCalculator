import pytest
from number import Number
from functions import xor_nums


def test_xor_integers():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)

    # 15 ^ 15 = 0
    res = xor_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 0
    assert res.as_int == 0


def test_xor_integers2():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(2)
    second.add_digit(8)

    # 15 ^ 28 = 19
    res = xor_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 19
