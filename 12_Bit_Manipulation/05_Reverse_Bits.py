class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0

        for i in range(32):
            bit = (n >> i) & 1
            res = res | (bit << (31 - i))
        return res

if __name__ == "__main__":
    sol = Solution()
    assert sol.reverseBits(43261596) == 964176192
    assert sol.reverseBits(4294967293) == 3221225471
    print("All test cases passed")