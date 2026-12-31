class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for _ in range(32):
            ans = n & 1 
            result = result << 1
            result += ans
            n = n >> 1

        return result