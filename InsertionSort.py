from typing import List
class Solution:
    def insertionsort(self, nums:List[int]):
        for i in range(1,len(nums)):
            j=i
            while j>0 and nums[j-1]>nums[j]:
                nums[j-1],nums[j]=nums[j],nums[j-1]
                j-=1
        
        return nums
        
result=Solution().insertionsort([2,3,4,1,5])
print(result)
    