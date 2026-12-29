class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map={}
        out=[]

        for i in range (len(nums)):
            need=target-nums[i]
            if(need in map):
                out.append(map[need])
                out.append(i)
            map[nums[i]]=i
        return out
                