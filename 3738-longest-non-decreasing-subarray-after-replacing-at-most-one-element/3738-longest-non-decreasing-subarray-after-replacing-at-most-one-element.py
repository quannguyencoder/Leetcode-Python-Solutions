class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        res, prev, l = 1, 0, 0
        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            length = r - l + 1
            res = max(res, min(length + 1, n))
            if l > 0 and (prev == 1 or length == 1 or nums[l - 2] <= nums[l] or nums[l - 1] <= nums[l + 1]):
                res = max(res, prev + length)
            prev = length
            l = r + 1
        return res