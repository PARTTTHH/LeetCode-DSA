# 485. Max Consecutive Ones

**LeetCode:** https://leetcode.com/problems/max-consecutive-ones/
**Difficulty:** Easy
**Pattern:** Arrays (running count)

## Approach
Loop through the array once, tracking the current run of 1s. If the 
element is 1, increase the current count. If it is 0, the run is over: 
compare the current count with the best so far (maxOnes), then reset the 
current count to 0 so it can be reused for the next run. After the loop, 
return max(maxOnes, currentOnes), because a run of 1s that reaches the 
end of the array never meets a 0 to trigger the comparison.

## Complexity
- Time: O(n) — a single pass
- Space: O(1) — two counter variables