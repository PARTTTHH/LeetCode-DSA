class Solution {
    public int subarraySum(int[] nums, int k) {
        int count = 0;

        for (int l = 0; l < nums.length; l++){
            int sum_ = 0;
            for (int r = l; r < nums.length; r++){
                sum_ += nums[r];
                if (sum_ == k){
                    count += 1;
                }
            }
        }
        return count;
    }
}