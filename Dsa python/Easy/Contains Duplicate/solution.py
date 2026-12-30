class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        newset=set([])
        for num in nums:
            if num in newset:
                return True
            else:
                newset.add(num)
        return False