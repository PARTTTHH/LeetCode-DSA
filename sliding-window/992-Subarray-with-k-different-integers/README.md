# 992. Subarrays with K Different Integers

**LeetCode:** https://leetcode.com/problems/subarrays-with-k-different-integers/
**Difficulty:** Hard
**Pattern:** Sliding Window (exactly k = atMost(k) - atMost(k-1))

## Approach
"Exactly k distinct" is awkward for a window, but "at most k distinct" is 
not: shrinking from the left never makes a valid window invalid. So 
count subarrays with at most k distinct values, subtract the count with 
at most k-1, and the difference is exactly k. atMost(k) is a standard 
variable window: expand right, track counts in a dict, shrink left while 
there are more than k distinct values (deleting zero-count keys), and 
add right - left + 1 per step (every subarray ending at right that stays 
valid).

## Complexity
- Time: O(n) — two linear passes, left only moves forward (amortized)
- Space: O(k) — the dict
