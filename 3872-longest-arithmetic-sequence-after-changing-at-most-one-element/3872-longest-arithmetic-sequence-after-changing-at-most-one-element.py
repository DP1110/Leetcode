class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        L = [1] * n
        R = [1] * n
        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2
        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        best = max(L)
        best = max(best, 1 + R[1], L[n - 2] + 1)
        for i in range(1, n - 1):
            best = max(best, L[i - 1] + 1, 1 + R[i + 1])
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                left = 1
                if i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d:
                    left = L[i - 1]
                right = 1
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    right = R[i + 1]
                best = max(best, left + 1 + right)
        return best