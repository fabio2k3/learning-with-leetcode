class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        dic_check1 = {}

        for i in range(len(pattern)):
            c = pattern[i]
            w = words[i]

            if c not in dic_check1:
                dic_check1[c] = w
            else:
                if dic_check1[c] != w:
                    return False

        dic_check2 = {}

        for i in range(len(pattern)):
            c = pattern[i]
            w = words[i]

            if w not in dic_check2:
                dic_check2[w] = c
            else:
                if dic_check2[w] != c:
                    return False

        return True