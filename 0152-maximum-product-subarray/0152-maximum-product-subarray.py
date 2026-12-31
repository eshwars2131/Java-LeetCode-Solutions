class Solution:
    def maxProduct(self, nums):
        hi = lo = best = nums[0]
        for x in nums[1:]:
            vals = (x, hi * x, lo * x)
            hi, lo = max(vals), min(vals)
            best = max(best, hi)
        return best
