import pytest
from number import Number
from functions import power_nums


def test_power_int():
    first = Number()
    first.add_digit(1)
    first.add_digit(2)

    second = Number()
    second.add_digit(2)

    # 12 ** 2 = 144
    res = power_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 0
    assert res.as_int == 144


def test_power_decimal():
    first = Number()
    first.add_digit(1)
    first.add_digit(2)
    first.add_period()
    first.add_digit(5)

    second = Number()
    second.add_digit(2)

    # 12.5 ** 2 = 156.25
    res = power_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 2
    assert res.as_int == 15625


def test_power_decimal_2():
    first = Number()
    first.add_digit(1)
    first.add_digit(7)
    first.add_period()
    first.add_digit(5)

    second = Number()
    second.add_digit(8)

    # 17.5 ** 8 = 8796388244.62890625
    res = power_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 9
    assert res.digits_after_period == 8
    assert res.as_int == 879638824462890625
