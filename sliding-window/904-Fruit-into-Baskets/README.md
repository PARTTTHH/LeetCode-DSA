# 904. Fruit Into Baskets

**LeetCode:** https://leetcode.com/problems/fruit-into-baskets/
**Difficulty:** Medium
**Pattern:** Sliding Window (variable size)

## Approach
Reframe: find the longest subarray containing at most 2 distinct values. 
Expand right, counting each fruit type in a dict. While the dict holds 
more than 2 types, shrink from the left, decrementing that type's count 
and deleting the key when it reaches 0 (so len(count) always equals the 
number of distinct types in the window). Track the maximum window length.

## Complexity
- Time: O(n) — left only moves forward (amortized)
- Space: O(1) — the dict never holds more than 3 keys
