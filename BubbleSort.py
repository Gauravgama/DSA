from typing import List

class Solution:

    def bubblesort(self, nums:List[int]) ->List[int]:
        
        for idx in range(len(nums)-1):
            bubbleSettled = 0
            for itr in range(len(nums)-1-idx):
                if nums[itr]>nums[itr+1]:
                    nums[itr],nums[itr+1]=nums[itr+1],nums[itr]
            bubbleSettled +=1
        return nums
    
result=Solution().bubblesort([64,34,25,12,22,11,90])
print(result)
