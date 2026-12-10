class Solution:
    def arrayChange(self, nums, operations):
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for a, b in operations:
            i = pos[a]
            nums[i] = b
            pos[b] = i
        return nums