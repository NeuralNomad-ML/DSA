class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        out=[x*x for x in nums ]
        return sorted(out)
        