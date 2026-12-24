class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        count = 0

        for i in range(len(nums)):
            map = {}
            for j in range(i, len(nums)):
                map[nums[j]] = map.get(nums[j], 0) + 1

                if len(map) == k:
                    count += 1
                elif len(map) > k:
                    break
        return count