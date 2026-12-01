class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        sign = 1

        if (dividend < 0) != (divisor < 0):
            sign = -1

        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        while dividend >= divisor:
            temp = divisor
            multiple = 1

            while (temp << 1) <= dividend:
                temp = temp << 1
                multiple = multiple << 1

            dividend -= temp
            quotient += multiple

        if sign == -1:
            quotient = -quotient

        return quotient