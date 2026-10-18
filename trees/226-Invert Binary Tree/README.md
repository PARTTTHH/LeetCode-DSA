# 226. Invert Binary Tree

**LeetCode:** https://leetcode.com/problems/invert-binary-tree/
**Difficulty:** Easy
**Pattern:** Trees (Recursion)

## Approach
At each node, swap its left and right children, then recursively invert 
both subtrees. Base case: a None node returns None. Return the root so 
the caller gets the inverted tree.

## Complexity
- Time: O(n) — every node visited once
- Space: O(h) — recursion call stack, h = tree height

## Notes
Solved on the first attempt after a 16-day break. Remembered to call the 
recursive method through self (the bug from Maximum Depth). Swap-then-
recurse and recurse-then-swap both work here, since each node is swapped 
exactly once either way.
