from typing import List
class Solution:
    def quicksort(self, nums:List[int], s:int, e:int) -> List[int]:
        
        if s < e:
            mid= (s+e)//2
            pivot=nums[mid]
            index=self.partition(nums,s,e,pivot)
            self.quicksort(nums,s,index-1)
            self.quicksort(nums,index,e)
        
        return nums
    
    def partition(self, nums:List[int], s:int, e:int, pivot:int) ->int:
        
        left =s
        right=e
        while left <= right:
            while nums[left] < pivot:
                left +=1
            
            while nums[right] > pivot:
                right -=1
            
            if left <=right:
                nums[left],nums[right] = nums[right],nums[left]
                left +=1
                right -=1
        
        return left
        
result = Solution().quicksort([3,6,8,10,1,2,1],0,6)
print(result)
                