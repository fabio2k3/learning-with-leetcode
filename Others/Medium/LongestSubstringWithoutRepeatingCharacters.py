class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        if len(s) == 0:
            return 0

        n = len(s)

        p1 = 0
        p2 = 1
        dic_val = {}

        dic_val[s[p1]] = 1
        
        res = 1

        while p1 < n and p2 < n:
            if s[p2] not in dic_val:
                dic_val[s[p2]] = 1
                res = max(res, p2 - p1 + 1)
                p2 += 1
            else:
                while s[p2] in dic_val and p1 < p2:
                    del dic_val[s[p1]]
                    p1 += 1
                dic_val[s[p2]] = 1
                res = max(res, p2 - p1 + 1)
                p2 += 1
        return res