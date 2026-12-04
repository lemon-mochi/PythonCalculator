import pytest
from number import Number
from functions import sub_nums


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


def test_sub_trailing_zero():
    first = Number()
    first.add_digit(7)
    first.add_digit(5)
    first.add_period()
    first.add_digit(4)
    first.add_digit(9)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(4)
    second.add_digit(9)

    # 75.49 - 34.49 = 41
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 41


def test_sub_trailing_zero_two():
    first = Number()
    first.add_digit(7)
    first.add_digit(5)
    first.add_period()
    first.add_digit(4)
    first.add_digit(9)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(2)
    second.add_digit(9)

    # 75.49 - 34.29 = 41.2
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 1
    assert res.as_int == 412


def test_sub_neg():
    first = Number()
    first.add_digit(7)
    first.add_digit(5)
    first.add_period()
    first.add_digit(4)
    first.add_digit(9)

    second = Number()
    second.add_digit(9)
    second.add_digit(4)
    second.add_period()
    second.add_digit(2)
    second.add_digit(9)

    # 75.49 - 97.29 = -21.8
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 1
    assert res.as_int == -188
    assert res.is_negative == True


def test_sub_equal_zero():
    first = Number()
    first.add_period()
    first.add_digit(8)
    first.add_digit(9)

    second = Number()
    second.add_period()
    second.add_digit(8)
    second.add_digit(9)

    # 0.89 - 0.89 = 0
    res = sub_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 0
    assert res.digits_after_period == 0
    assert res.as_int == 0
    assert res.is_negative == False
