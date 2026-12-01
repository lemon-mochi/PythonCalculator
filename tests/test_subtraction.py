import pytest
from number import Number, sub_nums


def test_sub_two_int():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)

    # 15 - 1 = 14
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 14

def test_sub_dec_from_int():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_period()
    second.add_digit(4)

    # 15 - 1.4 = 13.6
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 1
    assert res.as_int == 136

def test_sub_int_from_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(9)

    second = Number()
    second.add_digit(8)

    # 15.9 - 8 = 7.9
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 1
    assert res.as_int == 79

def test_sub_dec_from_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(9)

    second = Number()
    second.add_digit(1)
    second.add_period()
    second.add_digit(4)
    second.add_digit(7)

    # 15.9 - 1.47 = 14.43
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 2
    assert res.as_int == 1443
