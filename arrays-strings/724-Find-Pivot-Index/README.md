# 724. Find Pivot Index

**LeetCode:** https://leetcode.com/problems/find-pivot-index/
**Difficulty:** Easy
**Pattern:** Prefix Sum

## Approach
Compute the total sum once. Scan left to right, keeping left_sum (the sum 
of everything before index i). The sum to the right of i is 
total - left_sum - nums[i]. If the two sides are equal, i is the pivot, 
and because the scan goes left to right, the first match is the leftmost 
pivot. Otherwise add nums[i] to left_sum and continue. Return -1 if no 
index balances.

## Complexity
- Time: O(n) — one pass for the total, one for the scan
- Space: O(1) — two running sums

## Notes
(brute force: sum the left and right slices at every index, O(n^2), gave 
Time Limit Exceeded in Python and Java)
