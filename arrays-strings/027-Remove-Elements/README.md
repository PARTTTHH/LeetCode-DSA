# 27. Remove Element

**LeetCode:** https://leetcode.com/problems/remove-element/
**Difficulty:** Easy
**Pattern:** Two Pointers

## Approach
`left` scans from the front and `right` marks the end of the live part of 
the array. When nums[left] equals val, overwrite it with the last live 
element (nums[right - 1]) and shrink right by one, without advancing 
left, since the incoming value hasn't been checked yet. Otherwise advance 
left. When the pointers meet, right is the new length. Order of the 
remaining elements is not preserved, which the problem allows.

## Complexity
- Time: O(n) — each step either advances left or shrinks right
- Space: O(1) — in-place

