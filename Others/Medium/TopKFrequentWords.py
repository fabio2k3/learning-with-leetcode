import heapq
class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        dic_words = {}

        for w in words:
            if w not in dic_words:
                dic_words[w] = 1
            else:
                dic_words[w] += 1

        heap_max = []

        for key in dic_words:
            heapq.heappush(heap_max, (-1*dic_words[key], key))

        k_c = k

        res = []

        while k_c > 0:
            freq, val = heapq.heappop(heap_max)
            res.append(val)

            k_c -= 1

        return res 