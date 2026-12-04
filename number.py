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
