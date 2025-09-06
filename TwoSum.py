from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        res = []
        
        for index in range(len(nums)):
            if (target - nums[index]) in map:
                return [map[target - nums[index]], index]
            map[nums[index]] = index
            
    

result = Solution().twoSum([2,7,8,3],9)
print(result)