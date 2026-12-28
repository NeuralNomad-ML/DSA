class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        maximum=max(nums)
        ind= nums.index(maximum)
        for num in nums:
            if(num!=maximum and maximum<num*2):
                return -1
        return ind