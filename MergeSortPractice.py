from typing import List

class Solution:
    def mergesortalgo(self, nums:List[int]) -> List[int]:
        start:int=0
        end:int=len(nums)-1
        return self.mergesort(nums,start,end)
        
    def mergesort(self,nums:List[int], start:int, end:int) ->List[int]:
        
        if start >=end:
            return
        
        mid=(start + end)//2
        
        self.mergesort(nums, start, mid)
        self.mergesort(nums, mid+1,end)
        self.merge(nums,start,mid, end)
        
        return nums
    
    def merge(self,nums:List[int], start:int, mid:int, end:int):
        temp:List[int]=[]
        
        left = start
        right = mid+1
        while left <=mid and right<= end:
            if nums[left] <=nums[right]:
                temp.append(nums[left])
                left +=1
            else:
                temp.append(nums[right])
                right +=1
        
        temp.extend(nums[left: mid+1])
        temp.extend(nums[right: end+1])
        
        print(temp)     

        for i in range(len(temp)):
            nums[start + i] = temp[i]

result=Solution().mergesortalgo([3,2,1,4,5])
print(result)           