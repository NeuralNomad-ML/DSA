class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        missing=-1
        for i in range(len(nums)):
            if(i!=nums[i]):
                return i
        if(missing==-1):
            missing=len(nums)
        return missing