# 112. Path Sum

**LeetCode:** https://leetcode.com/problems/path-sum/
**Difficulty:** Easy
**Pattern:** Trees (Recursion)

## Approach
Carry a running sum down the tree with a nested helper. At each node, add 
its value. At a leaf (no left AND no right child), return whether the 
running sum equals targetSum. For non-leaf nodes, return True if either 
the left or the right subtree finds a valid path (logical OR). A None 
node returns False.

## Complexity
- Time: O(n) — worst case visits every node
- Space: O(h) — recursion call stack, h = tree height

