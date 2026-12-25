class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        count = 0
        prefix_sum = 0
        map_ = {0:1}

        for num in nums:
            prefix_sum += num

            if prefix_sum - k in map_:
                count += map_[prefix_sum - k]

            map_[prefix_sum] = map_.get(prefix_sum, 0) + 1

        return count