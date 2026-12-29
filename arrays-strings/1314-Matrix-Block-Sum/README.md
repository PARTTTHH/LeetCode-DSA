# 1314. Matrix Block Sum

**LeetCode:** https://leetcode.com/problems/matrix-block-sum/
**Difficulty:** Medium
**Pattern:** 2D Prefix Sum

## Approach
Build a (m+1) x (n+1) prefix table where prefix[i][j] is the sum of the 
rectangle from (0,0) to (i-1,j-1), with a padded row and column of 
zeros. prefix[i][j] = mat[i-1][j-1] + prefix[i-1][j] + prefix[i][j-1] - 
prefix[i-1][j-1]. For each cell, clamp the block to the matrix 
(max(0, i-k), min(m-1, i+k), same for columns), shift to prefix 
coordinates (+1), then get the rectangle sum by inclusion-exclusion: 
P[r2][c2] - P[r1-1][c2] - P[r2][c1-1] + P[r1-1][c1-1].

## Complexity
- Time: O(m * n) — one pass to build, one pass to answer
- Space: O(m * n) — the prefix table (plus the output)
