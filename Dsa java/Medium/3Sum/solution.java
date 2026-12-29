class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> out= new ArrayList<>();
        for(int i=0;i<nums.length-2;i++){
            if (i > 0 && nums[i] == nums[i-1])
                continue;
            int fixed=nums[i];
            int l=i+1;
            int r=nums.length-1;
            while(l<r){
                if(nums[l]+nums[r]==-fixed){
                    out.add(Arrays.asList(fixed,nums[l],nums[r]));
                    l++;
                    r--;
                    while(l < r && nums[l] == nums[l-1]) {
                        l++;
                    }
                    while(l < r && nums[r] == nums[r+1]) {
                        r--;
                    }
                }
                else if(nums[l]+nums[r]<-fixed){
                    l++;
                }
                else{
                    r--;
                }
            }
            
        }
        return out;
    }
}