import pytest
from number import Number
from functions import add_nums


def test_add_integers():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(1)
    second.add_digit(5)

    # 15 + 15 = 30
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == 30


def test_add_decimal():
    first = Number()
    first.add_digit(1)
    first.add_digit(2)
    first.add_period()
    first.add_digit(3)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(2)

    # 12.3 + 34.2 = 46.5
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 1
    assert res.as_int == 465


def test_add_int_and_dec():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(2)

    # 15 + 34.2 = 49.2
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 1
    assert res.as_int == 492


def test_add_dec_diff_nums():
    first = Number()
    first.add_digit(1)
    first.add_digit(5)
    first.add_period()
    first.add_digit(4)
    first.add_digit(9)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(2)

    # 15.49 + 34.2 = 49.69
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 2
    assert res.as_int == 4969


def test_add_digits_incr():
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

    # 75.49 + 34.2 = 109.69
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 2
    assert res.as_int == 10969


# next, I will implement what happens when you end up with trailing 0s after the period.
def test_add_trailing_zero():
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
    second.add_digit(5)
    second.add_digit(1)

    # 75.49 + 34.51 = 110
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 2
    assert res.digits_after_period == 0
    assert res.as_int == 110


def test_add_neg_int():
    first = Number()
    first.negate()
    first.add_digit(7)
    first.add_digit(5)
    first.add_period()
    first.add_digit(4)
    first.add_digit(9)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)
    second.add_period()
    second.add_digit(5)
    second.add_digit(1)

    # -75.49 + 34.51 = -40.98
    res = add_nums(first, second)
    print(res.as_int)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 2
    assert res.as_int == -4098
    assert res.is_negative == True


def test_neg_and_pos():
    first = Number()
    first.negate()
    first.add_digit(4)
    first.add_digit(5)

    second = Number()
    second.add_digit(3)
    second.add_digit(4)

    # -45 + 34 = -11
    res = add_nums(first, second)
    assert res.value is not None
    assert res.period_idx == 1
    assert res.digits_after_period == 0
    assert res.as_int == -11
    assert res.is_negative == True
