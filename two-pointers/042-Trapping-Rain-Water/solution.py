class Solution:
    def trap(self, height: list[int]) -> int:
        
        left = 0
        right = len(height) - 1
        
        left_Max = height[left]
        right_Max = height[right]
        water = 0

        while(left < right):

            if left_Max < right_Max:
                left += 1
                left_Max = max(left_Max, height[left])
                water += left_Max - height[left]
            else:
                right -= 1
                right_Max = max(right_Max, height[right])
                water += right_Max - height[right]

        return water