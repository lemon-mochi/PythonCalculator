from number import Number


def extract_digits(num: int) -> list:
    if num < 0:
        num = -num
    digits = []

    while num > 0:
        digits.append(num % 10)  # Extracts the last digit
        num //= 10  # Removes the last digit

    digits.reverse()
    return digits  # Reverses list to restore original order


def add_nums(one: Number, two: Number) -> Number:
    if one.digits_after_period > two.digits_after_period:
        temp = one
        one = two
        two = temp

    for _ in range(two.digits_after_period - one.digits_after_period):
        one.add_digit(0)

    result_as_int = one.as_int + two.as_int

    digits = extract_digits(result_as_int)

    # the index of the period is the length of the number
    # minus the number of digits after the period
    period_idx = len(digits) - two.digits_after_period - 1

    ret = Number.set_values(
        value=digits,
        period_idx=period_idx,
        digits_after_period=two.digits_after_period,
        as_int=result_as_int,
    )

    return ret


def sub_nums(one: Number, two: Number) -> Number:
    more_digits = max(one.digits_after_period, two.digits_after_period)
    for _ in range(two.digits_after_period - one.digits_after_period):
        one.add_digit(0)

    for _ in range(one.digits_after_period - two.digits_after_period):
        two.add_digit(0)

    result_as_int = one.as_int - two.as_int

    if result_as_int == 0:
        digits = [0]
        period_idx = 0
        digits_after_period = 0

    else:
        digits = extract_digits(result_as_int)
        period_idx = len(digits) - more_digits - 1
        digits_after_period = more_digits

    ret = Number.set_values(
        value=digits,
        period_idx=period_idx,
        digits_after_period=digits_after_period,
        as_int=result_as_int,
    )

    return ret


def mult_nums(one: Number, two: Number) -> Number:
    result_as_int = one.as_int * two.as_int

    digits = extract_digits(result_as_int)

    # the index of the period is the length of the number
    # minus the number of digits after the period
    total_digits_after_period = one.digits_after_period + two.digits_after_period
    period_idx = len(digits) - total_digits_after_period - 1

    ret = Number.set_values(
        value=digits,
        period_idx=period_idx,
        digits_after_period=total_digits_after_period,
        as_int=result_as_int,
    )

    return ret


def long_div(numerator: int, denominator: int) -> tuple[list, int, int]:
    if denominator == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    whole_part = numerator // denominator
    digits = extract_digits(whole_part)

    period_idx = len(digits) - 1

    remainder = numerator % denominator
    digits_after_period = 0
    while digits_after_period < 15 and remainder != 0:
        remainder *= 10
        digits.append(remainder // denominator)
        remainder %= denominator
        digits_after_period += 1

    return digits, period_idx, digits_after_period


def div_nums(one: Number, two: Number) -> Number:
    for _ in range(two.digits_after_period - one.digits_after_period):
        one.add_digit(0)

    for _ in range(one.digits_after_period - two.digits_after_period):
        two.add_digit(0)

    if one.is_negative:
        one.as_int = -one.as_int
    if two.is_negative:
        two.as_int = -two.as_int

    total_is_neg = one.is_negative ^ two.is_negative

    result_as_list, period_idx, digits_after_period = long_div(one.as_int, two.as_int)

    result_as_int = result_as_list[0]
    for i in range(1, len(result_as_list)):
        result_as_int *= 10
        result_as_int += result_as_list[i]

    if total_is_neg:
        result_as_int = -result_as_int

    ret = Number.set_values(
        value=result_as_list,
        period_idx=period_idx,
        digits_after_period=digits_after_period,
        as_int=result_as_int,
    )

    return ret


def power_nums(one: Number, two: Number) -> Number:
    if two.digits_after_period > 0:
        raise ValueError("Power must be an integer")
    if two.is_negative == True:
        raise ValueError("Power must be positive")

    result_as_int = one.as_int**two.as_int

    digits_after_period = one.digits_after_period * two.as_int

    digits = extract_digits(result_as_int)

    ret = Number.set_values(
        value=digits,
        period_idx=len(digits) - digits_after_period - 1,
        digits_after_period=digits_after_period,
        as_int=result_as_int,
    )

    return ret


def and_nums(one: Number, two: Number) -> Number:
    if one.digits_after_period > 0 or two.digits_after_period > 0:
        raise ValueError("Both numbers must be integers")

    result_as_int = one.as_int & two.as_int

    digits = extract_digits(result_as_int)

    ret = Number.set_values(
        value=digits,
        period_idx=len(digits) - 1,
        digits_after_period=0,
        as_int=result_as_int,
    )

    return ret


def or_nums(one: Number, two: Number) -> Number:
    if one.digits_after_period > 0 or two.digits_after_period > 0:
        raise ValueError("Both numbers must be integers")

    result_as_int = one.as_int | two.as_int

    digits = extract_digits(result_as_int)

    ret = Number.set_values(
        value=digits,
        period_idx=len(digits) - 1,
        digits_after_period=0,
        as_int=result_as_int,
    )

    return ret


def xor_nums(one: Number, two: Number) -> Number:
    if one.digits_after_period > 0 or two.digits_after_period > 0:
        raise ValueError("Both numbers must be integers")

    result_as_int = one.as_int ^ two.as_int

    digits = extract_digits(result_as_int)

    ret = Number.set_values(
        value=digits,
        period_idx=len(digits) - 1,
        digits_after_period=0,
        as_int=result_as_int,
    )

    return ret
