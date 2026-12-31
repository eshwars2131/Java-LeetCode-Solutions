from collections import Counter
class Solution:
    def majorityElement(self, nums):
        c = Counter(nums)
        return [x for x in c if c[x] > len(nums) // 3]
