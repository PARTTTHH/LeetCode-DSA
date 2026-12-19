# 42. Trapping Rain Water

**LeetCode:** https://leetcode.com/problems/trapping-rain-water/
**Difficulty:** Hard
**Pattern:** Two Pointers

## Approach
Water above a bar = (shorter of the tallest bar on its left and the 
tallest bar on its right) - its own height. Instead of precomputing both 
maxes for every position, use two pointers from the ends, tracking 
left_Max and right_Max. Always move the pointer on the side with the 
smaller max: that side is the bottleneck, so its water can be settled 
using only its own max, because the other side is guaranteed to be at 
least as tall. Update the max first, then add (max - height) to the 
total.

## Complexity
- Time: O(n) — each pointer moves inward, one pass total
- Space: O(1) — two pointers, two maxes, a running total
