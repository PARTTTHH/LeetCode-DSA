# 713. Subarray Product Less Than K

**LeetCode:** https://leetcode.com/problems/subarray-product-less-than-k/
**Difficulty:** Medium
**Pattern:** Sliding Window (variable size)

## Approach
Keep a running product of the window [left, right]. Expand right, 
multiplying in nums[right]. While the product is >= k, shrink from the 
left by dividing out nums[left] and advancing left. After that, the 
window is the longest valid one ending at right, and every subarray 
ending at right and starting between left and right also has product < k 
(all values are positive, so a shorter subarray has a smaller product). 
Add right - left + 1 to the count. If k <= 1, return 0 immediately: all 
values are >= 1, so no product can be below 1.

## Complexity
- Time: O(n) — left only moves forward (amortized)
- Space: O(1) — a few variables

Brute force (check every subarray) got Time Limit Exceeded. Optimised to 
the sliding window. The k <= 1 guard is required: without it, left runs 
past the end of the array and the division indexes out of range.
