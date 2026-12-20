class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:

        maxOnes = 0
        currentOnes = 0     

        for j in range(len(nums)):

            if nums[j] == 1:
                currentOnes += 1
            else:
                maxOnes = max(maxOnes, currentOnes)
                currentOnes = 0

        return max(maxOnes, currentOnes)