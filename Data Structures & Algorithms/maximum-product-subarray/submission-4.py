class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[-1]
        cur_max, cur_min = 1, 1

        for n in reversed(nums):
            options = (n, cur_max * n, cur_min * n)
            cur_max, cur_min = max(options), min(options)
            res = max(cur_max, res)

        return res