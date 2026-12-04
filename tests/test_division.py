import pytest
from number import Number
from functions import div_nums


def test_div_integers():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(3)

    # 15 / 3 = 5
    res = div_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 0
    assert res.as_int == 5


def test_div_integers_with_remainder():
    first = Number()
    first.add_digit(1)
    first.add_digit(9)

    second = Number()
    second.add_digit(3)

    # 19 / 6 = 6.333333333333...
    res = div_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 15  # so that it does not go on forever
    assert res.as_int == 6333333333333333


def test_div_int_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(2)
    second.add_period()
    second.add_digit(5)

    # 15 / 2.5 = 6
    res = div_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 0
    assert res.as_int == 6


def test_div_dec_int():
    first = Number()
    first.add_digit(8)
    first.add_digit(8)
    first.add_period()
    first.add_digit(4)

    second = Number()
    second.add_digit(1)
    second.add_digit(2)

    # 88.4 / 12
    res = div_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 15  # so that it does not go on forever
    assert res.as_int == 7366666666666666


def test_div_dec_int():
    first = Number()
    first.add_digit(8)
    first.add_digit(8)
    first.add_period()
    first.add_digit(4)

    second = Number()
    second.negate()
    second.add_digit(1)
    second.add_digit(2)

    # -88.4 / 12
    res = div_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 15  # so that it does not go on forever
    assert res.as_int == -7366666666666666
    assert res.is_negative == True
