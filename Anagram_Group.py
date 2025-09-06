from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result:List[List[str]]=[]
        str_map={}

        for idx in range(len(strs)):
            s=sorted(strs[idx])
            s=''.join(s)
            if s in str_map:
                str_map[s] +=str(idx)
            else:
                str_map[s] =str(idx)
        
        for v in str_map.values():
            r=[]
            for idx in v:
                r.append(strs[int(idx)])
            result.append(r)

        return result
    
result = Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"])
print(result) 
char = 'abc'





        
