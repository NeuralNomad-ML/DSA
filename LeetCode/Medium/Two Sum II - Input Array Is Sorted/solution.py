class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map={}
        for i,val in enumerate(nums):
            need=target-val
            if(need in map):
                return [map[need]+1,i+1]
            map[val]=i
        