# 239. Sliding Window Maximum

**LeetCode:** https://leetcode.com/problems/sliding-window-maximum/
**Difficulty:** Hard
**Pattern:** Sliding Window (monotonic deque)

## Approach
Keep a deque of indices whose values are in decreasing order, so the 
front is always the maximum of the current window. For each right: 
(1) pop from the front while that index has left the window 
(index <= right - k); (2) pop from the back while its value is smaller 
than nums[right], since a smaller value before a larger one can never be 
a maximum again; (3) append right. Once the first full window is formed 
(right >= k - 1), record nums[deque[0]].

## Complexity
- Time: O(n) — each index is pushed once and popped at most once
- Space: O(k) — the deque, plus the output list
