# this does not yet work with negative numbers.
class Number:
    def __init__(self):
        self.value = []
        self.period_idx = -1
        self.period_set = False
        self.digits_after_period = 0
        self.as_int = None

    @classmethod
    def set_values(self, value, period_idx, digits_after_period, as_int):
        self.value = value
        self.period_idx = period_idx
        self.period_set = True
        self.digits_after_period = digits_after_period
        self.as_int = as_int
        return self

    def add_digit(self, digit):
        self.value.append(digit)
        if not self.period_set:
            self.period_idx += 1
        else:
            self.digits_after_period += 1

        if self.as_int is None:
            self.as_int = digit
        else:
            self.as_int *= 10
            self.as_int += digit

    def add_period(self):
        self.period_set = True


def extract_digits(num: int) -> list:
    digits = []

    while num > 0:
        digits.append(num % 10)  # Extracts the last digit
        num //= 10               # Removes the last digit

    digits.reverse()
    return digits  # Reverses list to restore original order

# sometimes, the digits at the end and to the right of the period will be 0.
# I will to handle that case by removing the trailing 0s.
def add_nums(one: Number, two: Number) -> Number:
    if (one.digits_after_period > two.digits_after_period):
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
        as_int=result_as_int
    )

    return ret

# sometimes, the digits at the end and to the right of the period will be 0.
# I will to handle that case by removing the trailing 0s.
def sub_nums(one: Number, two: Number) -> Number:
    more_digits = max(one.digits_after_period, two.digits_after_period)
    for _ in range(two.digits_after_period - one.digits_after_period):
        one.add_digit(0)

    for _ in range(one.digits_after_period - two.digits_after_period):
        two.add_digit(0)

    result_as_int = one.as_int - two.as_int

    digits = extract_digits(result_as_int)


    period_idx = len(digits) - more_digits - 1

    ret = Number.set_values(
        value=digits,
        period_idx=period_idx,
        digits_after_period=more_digits,
        as_int=result_as_int
    )

    return ret

def mult_nums(one: Number, two: Number) -> Number:
    result_as_int = one.as_int * two.as_int

    digits = extract_digits(result_as_int)

    # the index of the period is the length of the number 
    # minus the number of digits after the period
    total_digits_after_period = (
        one.digits_after_period + two.digits_after_period
    )
    period_idx = len(digits) - total_digits_after_period - 1

    ret = Number.set_values(
        value=digits,
        period_idx=period_idx,
        digits_after_period=total_digits_after_period,
        as_int=result_as_int
    )

    return ret