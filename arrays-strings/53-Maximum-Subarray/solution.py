class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res = nums[0]
        max_ending = nums[0]

        for i in range(1, len(nums)):
            
            max_ending = max(max_ending + nums[i], nums[i])

            res = max(res, max_ending)

        return res