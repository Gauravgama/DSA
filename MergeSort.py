from typing import List


class Solution:
 
    def mergesort(self, bucket:List[int], low:int, high:int) -> List[int]:

        if low>=high:
            return
        
        mid:int=(low + high)//2
        self.mergesort(bucket, low, mid)
        self.mergesort(bucket, mid+1, high)
        self.merge(bucket, low, mid, high)

        return bucket
    
    def merge(self, bucket:List[int], low:int, mid:int, high:int):
        temp:List[int]=[]
        left:int=low
        right:int=mid+1

        while left <=mid and right <=high:
            if bucket[left] <= bucket[right]:
                temp.append(bucket[left])
                left +=1
            else:
                temp.append(bucket[right])
                right +=1
        
        temp.extend(bucket[left:mid+1])
        temp.extend(bucket[right:high+1])
        
        for i in range(len(temp)):
            bucket[low + i] = temp[i]

bucket=Solution().mergesort([38,27,43,3,9,82,10], 0, 6)
print(bucket) 