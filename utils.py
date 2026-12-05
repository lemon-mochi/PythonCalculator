def extract_digits(num: int) -> list:
    if num < 0:
        num = -num
    if num == 0:
        return [0]
    digits = []

    while num > 0:
        digits.append(num % 10)  # Extracts the last digit
        num //= 10  # Removes the last digit

    digits.reverse()
    return digits  # Reverses list to restore original order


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
