class Solution:
    def maxSubarraySum(self, arr, k):
        
        n = len(arr)
        
        window_sum = sum(arr[:k])
        max_window_sum = window_sum
        
        for i in range(k, n):
            window_sum += arr[i] - arr[i - k]
            
            max_window_sum = max(max_window_sum, window_sum)
        
        return max_window_sum 