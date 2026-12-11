class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ones = 0
        twos = 0

        for num in nums:
            # Add num's bits to twos if already in ones, then remove those from ones
            twos |= ones & num
            ones ^= num

            # Bits present in both ones and twos have appeared 3 times; clear them
            threes = ones & twos
            ones &= ~threes
            twos &= ~threes

        # Note: in Python, ints have arbitrary precision, so if a 32-bit negative
        # number is expected on systems with signed 32-bit assumptions, normalize:
        if ones >= (1 << 31):
            ones -= (1 << 32)

        return ones