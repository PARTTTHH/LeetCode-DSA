# 974. Subarray Sums Divisible by K

**LeetCode:** https://leetcode.com/problems/subarray-sums-divisible-by-k/
**Difficulty:** Medium
**Pattern:** Prefix Sum (remainders) + Hash Map

## Approach
Track the running prefix sum modulo k. Two prefix sums with the same 
remainder mean the elements between them sum to a multiple of k. Keep a 
dict of how many times each remainder has been seen, starting with 
{0: 1} (so subarrays beginning at index 0 count). For each element: 
update the prefix, take its remainder, add the number of earlier 
occurrences of that remainder to the answer, then record this one.

## Complexity
- Time: O(n) — one pass
- Space: O(k) — at most k distinct remainders
