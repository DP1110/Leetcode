class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        pre = 0
        best = -1
        idx = 0
        for i in range(n):
            pre += nums[i]
            left = pre // (i + 1)
            if i == n - 1:
                right = 0
            else:
                right = (total - pre) // (n - i - 1)
            d = abs(left - right)
            if best == -1 or d < best:
                best = d
                idx = i
        return idx