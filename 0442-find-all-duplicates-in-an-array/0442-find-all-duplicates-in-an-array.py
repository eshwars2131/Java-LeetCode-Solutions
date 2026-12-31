class Solution:
    def findDuplicates(self, nums):
        out = []
        for x in nums:
            i = abs(x) - 1
            if nums[i] < 0:
                out.append(abs(x))
            nums[i] = -nums[i]
        return out
