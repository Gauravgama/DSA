from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}

        for num in nums:
            count[num] =1 + count.get(num, 0)
        
        bucket=[]
        for num,count in count.items():
            bucket.append([count,num])
        
        bucket.sort()

        print(bucket)
        
        result=[]
        while len(result) < k:
            result.append(bucket.pop()[1])
        
        return result
 
result = Solution().topKFrequent([1,1,1,2,2,2,3],2)
print(result)