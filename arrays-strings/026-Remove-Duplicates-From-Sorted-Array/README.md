# 26. Remove Duplicates from Sorted Array

**LeetCode:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/
**Difficulty:** Easy
**Pattern:** Two Pointers (read/write)

## Approach
The array is sorted, so duplicates sit next to each other. `right` scans 
every index; `left` is the next slot where a unique value should be 
written. Whenever nums[right] differs from nums[right - 1], it's a new 
unique value, so copy it to nums[left] and advance left. Return left, 
which is the count of unique values; the first `left` slots hold them in 
order.

## Complexity
- Time: O(n) — single pass
- Space: O(1) — in-place, two index variables

## Notes
Same read/write pointer shape as Move Zeroes: one pointer scans, the 
other marks where the next kept value goes. Starting left at 1 works 
because the first element is always unique, and LeetCode guarantees at 
least one element.
