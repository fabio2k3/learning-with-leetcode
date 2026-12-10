import heapq
class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        n = len(arr)

        dic_val = {}

        for num in arr:
            if num not in dic_val:
                dic_val[num] = 1
            else:
                dic_val[num] += 1

        heap = []

        for key in dic_val:
            heapq.heappush(heap, (-1*dic_val[key], key))

        res = 0
        while heap:
            value, _ = heapq.heappop(heap)
            value *= (-1)

            if n - value <= len(arr) // 2:
                res += 1
                return res
            else:
                n -= value
                res += 1