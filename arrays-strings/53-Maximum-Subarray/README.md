# 53. Maximum Subarray

**LeetCode:** https://leetcode.com/problems/maximum-subarray/
**Difficulty:** Medium
**Pattern:** Kadane's Algorithm (DP-style)

## Approach
At each index there are only two choices: extend the best subarray that 
ended at the previous index, or start a new subarray at the current 
element. max_ending = max(max_ending + nums[i], nums[i]) picks the 
better one, and res keeps the largest value of max_ending seen. Both 
start from nums[0] (not 0), so an all-negative array correctly returns 
its largest element.

## Complexity
- Time: O(n) — one pass
- Space: O(1) — two variables

## Notes
(brute force: check every subarray, O(n^2), gave Time Limit Exceeded; 
what led you to "extend or restart")
