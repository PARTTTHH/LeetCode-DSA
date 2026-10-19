# 101. Symmetric Tree

**LeetCode:** https://leetcode.com/problems/symmetric-tree/
**Difficulty:** Easy
**Pattern:** Trees (Recursion)

## Approach
A tree is symmetric if it mirrors itself. Recurse on two nodes at once, 
like Same Tree, but cross-pair the children: root1.left with root2.right, 
and root1.right with root2.left. Base cases: both None means True, exactly 
one None means False, values differ means False. Start the first call by 
passing the root as both arguments.

## Complexity
- Time: O(n) — every node visited about once
- Space: O(h) — recursion call stack, h = tree height

## Notes
Solved with one syntax error, no logic bugs. The key step was seeing that 
a mirror check is the Same Tree lockstep with the left/right pairing 
swapped. Used a nested helper, so no self. prefix was needed.
