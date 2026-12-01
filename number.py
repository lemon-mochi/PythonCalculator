class Number:
    def __init__(self):
        self.value = []
        self.period_idx = -1
        self.period_set = False
        self.digits_after_period = 0
        self.as_int = None

    def __init__(self, value, period_idx, digits_after_period, as_int):
        self.value = value
        self.period_idx = period_idx
        self.digits_after_period = digits_after_period
        self.as_int = as_int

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

    while result_as_int > 0:
        digits.append(result_as_int % 10)  # Extracts the last digit
        result_as_int //= 10               # Removes the last digit

    return digits.reverse()  # Reverses list to restore original order


def add_nums(one: Number, two: Number) -> Number:
    if (one.digits_after_period > two.digits_after_period):
        temp = one
        one = two
        two = temp

    for _ in range(two.digits_after_period - one.digits_after_period):
        one.value.add_digit(0)

    result_as_int = one.as_int + two.as_int

    digits = extract_digits(result_as_int)

    # the index of the period is the length of the number 
    # minus the number of digits after the period
    period_idx = len(digits) - two.digits_after_period

    ret = Number(
        value=digits,
        period_idx=period_idx,
        digits_after_period=two.digits_after_period,
        as_int=result_as_int
    )

    return ret

# def sub_nums(one: Number, two: Number) -> Number:
