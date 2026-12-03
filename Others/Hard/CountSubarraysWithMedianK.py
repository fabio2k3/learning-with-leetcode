class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        pos = nums.index(k)

        balance = 0
        freq = {0: 1}

        for i in range(pos + 1, len(nums)):
            balance += 1 if nums[i] > k else -1
            freq[balance] = freq.get(balance, 0) + 1

        ans = 0
        balance = 0

        for i in range(pos, -1, -1):
            if nums[i] != k:
                balance += 1 if nums[i] > k else -1

            ans += freq.get(-balance, 0)
            ans += freq.get(1 - balance, 0)

        return ans