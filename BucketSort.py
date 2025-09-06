from typing import List
class Solution:
    def bucketsort(self, nums:List[int]) -> List[int]:
        if len(nums) ==0:
            return nums

        n=len(nums)
        buckets:List[int] = [[] for _ in range(n)]
        
        max=nums[0]
        for idx in range(1, len(nums)):
            if nums[idx]>max:
                max=nums[idx]
        
        for element in nums:
            normalized_value=element/(max+1)
            bucket_id=int(n * normalized_value)
            buckets[bucket_id].append(element)

        print(f"Before sorting bucket: {buckets}")
        for bucket in buckets:
            self.insertionsort(bucket)
        
        print(f"After sorting bucket: {buckets}")

        result=[]
        for bucket in buckets:
            result.extend(bucket)
        
        return result
    
    def insertionsort(self, bucket:List[int]) -> List[int]:
        
        for i in range(1, len(bucket)):
            j=i
            while j>0 and bucket[j-1] > bucket[j]:
                bucket[j-1], bucket[j]= bucket[j],bucket[j-1]
                j-=1
        return bucket

result=Solution().bucketsort([4,3,2,1,0])
print(result)
        
        
        