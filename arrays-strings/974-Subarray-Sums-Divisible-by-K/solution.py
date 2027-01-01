class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count = 0
        prefix_sum = 0
        remender_map = {0: 1}

        for num in nums:
            prefix_sum += num
            rem = prefix_sum % k

            if rem < 0:
                rem + k
            
            if rem in remender_map:
                count += remender_map[rem]
            
            remender_map[rem] = remender_map.get(rem, 0) + 1
        
        return count