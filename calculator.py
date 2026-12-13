from math import isqrt


class Calculator:
    @staticmethod
    def add(left: int | float, right: int | float) -> int | float:
        return left + right

    @staticmethod
    def divide(dividend: int | float, divisor: int | float) -> float:
        return dividend / divisor

    @staticmethod
    def is_prime_number(number: int) -> bool:
        if number < 2:
            return False

        for divisor in range(2, isqrt(number) + 1):
            if number % divisor == 0:
                return False

        return True
