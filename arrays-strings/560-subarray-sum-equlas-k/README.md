# 560. Subarray Sum Equals K

**LeetCode:** https://leetcode.com/problems/subarray-sum-equals-k/
**Difficulty:** Medium
**Pattern:** Prefix Sum + Hash Map

## Approach
Keep a running prefix sum. A subarray ending at the current index sums to 
k exactly when some earlier prefix equals (current prefix - k). Store the 
count of each prefix value seen so far in a dict, starting with {0: 1} 
(so subarrays starting at index 0 are counted). For each element: update 
the prefix, add the count stored for (prefix - k), THEN record the 
current prefix. Looking up before inserting avoids counting empty 
subarrays when k = 0.

## Complexity
- Time: O(n)
- Space: O(n) — the prefix-count dict
