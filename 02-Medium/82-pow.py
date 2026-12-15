class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        def helper(base, exp):
            if exp == 0:
                return 1.0
            half = helper(base * base, exp // 2)
            return half * base if exp % 2 == 1 else half

        if n < 0:
            return 1.0 / helper(x, -n)
        return helper(x, n)