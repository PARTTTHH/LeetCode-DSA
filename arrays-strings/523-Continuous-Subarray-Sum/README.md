# 523. Continuous Subarray Sum

**LeetCode:** https://leetcode.com/problems/continuous-subarray-sum/
**Difficulty:** Medium
**Pattern:** Prefix Sum (remainders) + Hash Map

## Approach
Track the running prefix sum modulo k. If the same remainder appears at 
two indices, the elements between them sum to a multiple of k. Store the 
FIRST index at which each remainder appears (earliest index = longest 
subarray), starting with {0: -1} so a subarray beginning at index 0 can 
match. When the current remainder was seen before, return True if the 
index gap is at least 2 (the subarray must have two or more elements). 
Only store a remainder when it is new.

## Complexity
- Time: O(n) — one pass
- Space: O(min(n, k)) — at most k distinct remainders
