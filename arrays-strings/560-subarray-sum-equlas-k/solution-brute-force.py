class Solution:

    def subarraySum(self, nums: List[int], k: int) -> int:
        counter = 0

        for l in range(len(nums)):
            sum_ = 0

            for r in range(l, len(nums)):
                sum_ += nums[r]
                if sum_ == k:
                    counter += 1
        return counter 