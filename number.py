# this does not yet work with negative numbers.
class Number:
    def __init__(self):
        self.value = []
        self.period_idx = -1
        self.period_set = False
        self.digits_after_period = 0
        self.as_int = None
        self.as_str = ""
        self.is_negative = False

    @classmethod
    def set_values(self, value, period_idx, digits_after_period, as_int):
        self.value = value
        self.period_idx = period_idx
        self.period_set = True
        self.digits_after_period = digits_after_period
        self.as_int = as_int
        self.as_str = ""

        if as_int >= 0:
            self.is_negative = False
        else:
            self.is_negative = True

        # remove trailing 0s
        while self.digits_after_period > 0 and self.value[-1] == 0:
            del self.value[-1]
            self.digits_after_period -= 1
            self.as_int /= 10

        # construct as_str
        i = 0
        if self.is_negative:
            self.as_str += "-"

        while i <= self.period_idx:
            self.as_str += str(self.value[i])
            i += 1

        if self.digits_after_period > 0:
            self.as_str += "."

        j = 0
        while j < self.digits_after_period:
            self.as_str += str(self.value[i])
            j += 1
            i += 1

        return self

    def add_digit(self, digit):
        self.value.append(digit)

        if not self.period_set:
            self.period_idx += 1
        else:
            self.digits_after_period += 1

        if self.as_int is None:
            if self.is_negative:
                self.as_int = -digit
            else:
                self.as_int = digit
            self.as_str += str(digit)
        else:
            self.as_int *= 10
            if self.is_negative:
                self.as_int -= digit
            else:
                self.as_int += digit
            self.as_str += str(digit)

    def add_period(self):
        if self.period_set:
            # cannot have multiple decimal points
            return
        self.period_set = True
        if not self.as_str:
            self.as_str = "0."
            self.as_int = 0
        else:
            self.as_str += "."

    def negate(self):
        # this must be called while value is still empty
        if len(self.value) != 0:
            return

        self.is_negative = True
        self.as_str = "-"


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
