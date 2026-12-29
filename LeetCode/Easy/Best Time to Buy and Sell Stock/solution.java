class Solution {
    public int maxProfit(int[] prices) {
        int minprice=Integer.MAX_VALUE;
        int maxProfit=0;
        for(int i=0;i<prices.length;i++){
            minprice=Math.min(minprice,prices[i]);
            int profit=prices[i]-minprice;
            maxProfit=Math.max(profit,maxProfit);
        }
        return maxProfit;
    }
}