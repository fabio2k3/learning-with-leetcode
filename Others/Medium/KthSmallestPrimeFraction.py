import heapq
class Solution:
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:
        heap_min = []

        for i in range(len(arr)):
            for j in range(i+1, len(arr)):
                heapq.heappush(heap_min, (arr[i]/arr[j], (arr[i], arr[j])))

        k_c = k

        res = []

        while True:
            val, nums = heapq.heappop(heap_min)
            k_c -= 1
            if k_c == 0:
                res.append(nums[0])
                res.append(nums[1])
                break

        return res