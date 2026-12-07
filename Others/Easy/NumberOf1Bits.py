class Solution:
    def hammingWeight(self, n: int) -> int:
        if n == 0:
            return 0
        
        res = 1

        n_copy = n

        while n_copy > 1:
            if n_copy % 2 == 1:
                res += 1
            
            n_copy //= 2

        return res