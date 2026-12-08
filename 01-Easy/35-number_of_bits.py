class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        count = 0  # Tracks how many '1' bits are found
        while n:
            n &= n - 1  # Drops the rightmost set bit
            count += 1  # Increment counter for each dropped '1' bit
        return count