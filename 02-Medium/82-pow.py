class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        if n == 0:
            return 1.0

        exp = abs(n)
        result = 1.0
        base = float(x)

        if n < 0:
            base = 1.0 / base

        while exp > 0:
            if exp % 2 == 1:      # Current bit of exponent is 1
                result *= base
            base *= base          # Square the base for the next bit
            exp //= 2             # Shift exponent right by 1 bit

        return result