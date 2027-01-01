class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [0] * n
        answer[0] = 1

        for l in range(1, n):
            answer[l] = answer[l - 1] * nums[l - 1]
        
        right_product = 1
        for r in range(n-1, -1, -1):
            answer[r] *= right_product
            right_product *= nums[r]

        return answer