# 88. Merge Sorted Array

**LeetCode:** https://leetcode.com/problems/merge-sorted-array/
**Difficulty:** Easy
**Pattern:** Two Pointers (fill from the back)

## Approach
nums1 has m real elements followed by n empty slots. Merge from the back: 
x points at the last real element of nums1, y at the last element of 
nums2, and z at the last slot of nums1. At each step, place the larger of 
nums1[x] and nums2[y] at nums1[z] and move that pointer back. Filling 
from the back means no unread value in nums1 is ever overwritten. If 
nums1 is exhausted (x < 0), copy the rest of nums2. If nums2 is exhausted 
(y < 0), stop: the remaining nums1 elements are already in place.

## Complexity
- Time: O(m + n) — one backward pass
- Space: O(1) — in-place
