class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        # Negative numbers aren't palindromes; numbers ending in 0 aren't either (except 0 itself)
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted_half = 0
        while x > reverted_half:
            reverted_half = reverted_half * 10 + x % 10
            x //= 10

        # For even digits: x == reverted_half
        # For odd digits: x == reverted_half // 10 (middle digit doesn't matter)
        return x == reverted_half or x == reverted_half // 10