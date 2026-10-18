# 100. Same Tree

**LeetCode:** https://leetcode.com/problems/same-tree/
**Difficulty:** Easy
**Pattern:** Trees (Recursion)

## Approach
Recurse on both trees in lockstep. Three base cases at each pair of 
nodes: both None means the trees match here (True); exactly one None 
means the structure differs (False); both exist but values differ means 
False. Otherwise the trees are the same only if the left subtrees match 
AND the right subtrees match.

## Complexity
- Time: O(n) — n is the smaller tree's size, stops at the first mismatch
- Space: O(h) — recursion call stack, h = tree height

## Notes
Solved on the first attempt with no stuck points. Thinking through the 
three base cases first (both None, one None, both present) made the 
recursive part trivial. Used a nested helper, so no self. prefix was 
needed for the recursive calls.
