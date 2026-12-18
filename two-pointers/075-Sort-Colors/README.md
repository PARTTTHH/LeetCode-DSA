# 75. Sort Colors

**LeetCode:** https://leetcode.com/problems/sort-colors/
**Difficulty:** Medium
**Pattern:** Two Pointers (Dutch National Flag, three pointers)

## Approach
Three pointers: `low` starts at 0, `high` starts at len(nums) - 1, and 
`mid` scans from 0. `low` owns the territory of 0s (everything before it 
is 0), `high` owns the territory of 2s (everything after it is 2), and 
`mid` walks through the unknown middle. At each step:
- nums[mid] == 0: swap with low, then move both low and mid forward
- nums[mid] == 2: swap with high, then move high back (mid stays put, 
  because the value that arrived from high hasn't been checked yet)
- nums[mid] == 1: already in the right region, just move mid forward
Stop when mid passes high. Everything is sorted in a single pass.

## Complexity
- Time: O(n) — single pass, each element handled a constant number of times
- Space: O(1) — in-place, three index variables
