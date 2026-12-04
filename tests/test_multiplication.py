import pytest
from number import Number
from functions import mult_nums


def test_mult_integers():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)

    # 15 * 15 = 225
    res = mult_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 0
    assert res.as_int == 225


def test_mult_int_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)
    second.add_period()
    second.add_digit(7)

    # 15 * 15.7 = 235.5
    res = mult_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 1
    assert res.as_int == 2355


def test_mult_two_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(9)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)
    second.add_period()
    second.add_digit(7)

    # 15.9 * 15.7 = 249.63
    res = mult_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 2
    assert res.as_int == 24963


def test_mult_trailing_zero():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(2)
    second.add_period()
    second.add_digit(0)

    # 15.5 * 12 = 186
    res = mult_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 0
    assert res.as_int == 186


def test_mult_neg():
    first = Number()
    first.negate()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(2)
    second.add_period()
    second.add_digit(0)

    # -15.5 * 12 = 186
    res = mult_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 0
    assert res.as_int == -186
    assert res.is_negative == True
