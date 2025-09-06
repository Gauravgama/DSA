from typing import List
class Solution:
    def selectionsort(self,nums:List[int]) ->List[int]:
        end=len(nums)

        for i in range(0,end-1):
            min_index=i
            for j in range(i+1,end):
                if nums[j] < nums[min_index]:
                    min_index=j
            nums[i],nums[min_index]=nums[min_index],nums[i]
        
        return nums

result=Solution().selectionsort([64,25,12,22,11])
print(result)

