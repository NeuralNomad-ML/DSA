class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        newset=set([])
        for num in nums:
            if(num in newset):
                return num
            newset.add(num)
        