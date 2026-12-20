# Max Sum Subarray of size K

**GeeksforGeeks:** https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1
**Difficulty:** Easy
**Pattern:** Sliding Window (fixed size)

## Approach
Compute the sum of the first window of size k directly. Then slide the 
window one step at a time: add the element entering on the right (arr[i]) 
and subtract the element leaving on the left (arr[i - k]), instead of 
re-summing k elements. Track the maximum window sum seen, starting from 
the first window's sum.

## Complexity
- Time: O(n) — one pass to build the first window, one pass to slide
- Space: O(1) — a few tracking variables
