class Solution:
    def maxProduct(self, nums):
        a = sorted((abs(x) for x in nums), reverse=True)
        return 100000 * a[0] * a[1]