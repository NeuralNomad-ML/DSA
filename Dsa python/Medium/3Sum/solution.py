class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
         nums.sort()
         out=[]
         for i in range(len(nums)-2):
            fixed=nums[i]
            if(i>0 and nums[i]==nums[i-1]):
                continue
            l=i+1
            r=len(nums)-1
            while(l<r):
                sum=fixed+nums[l]+nums[r]
                if(sum==0):
                    out.append([fixed,nums[l],nums[r]])
                    l=l+1
                    r=r-1
                    while(l<r and nums[l]==nums[l-1]):
                        l=l+1
                    while(l<r and nums[r]==nums[r+1]):
                        r=r-1
                elif(sum<0):
                    l=l+1
                else:
                    r=r-1
         return out
