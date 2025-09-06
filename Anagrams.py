class Solution:

    #O(n log n) time complexity and O(1) space complexity
    # def isAnagram(self, s: str, t: str) -> bool:
    #     sorted_s = sorted(s)
    #     sorted_t = sorted(t)    
    #     if (sorted_s == sorted_t):
    #         return True
    #     return False

    #O(n) time complexity and O(n) space complexity
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        s_map, t_map = {}, {}
        for char in s:
            s_map[char] = 1 + s_map.get(char, 0)
            t_map[char] = 1 + t_map.get(char, 0)
        
        for k in s_map:
            if s_map[k] != t_map.get(k, 0):
                return False
        return True
    
    #Same complexity as above but using Counter from collections
    #from collections import Counter
    #under the hood Counter creates a hashmap of char frequencies
    #return Counter(s) == Counter(t)


result = Solution().isAnagram("anagram", "nagaram")
print(result)   