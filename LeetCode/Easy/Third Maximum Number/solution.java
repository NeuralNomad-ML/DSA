class Solution {
    public int thirdMax(int[] nums) {
        TreeSet<Integer> set = new TreeSet<>(Collections.reverseOrder());
        for(int num : nums){
            set.add(num);
        }
        if(set.size()<3){
            return set.first();
        }
        return set.toArray(new Integer[0])[2];


    }
}