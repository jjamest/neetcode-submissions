class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i):
            if i == len(nums) - 1:
                return (nums[i], nums[i])
            elif i in memo:
                return memo[i]

            max_num, min_num = dfs(i + 1)
            options = (nums[i], nums[i] * max_num, nums[i] * min_num)
            memo[i] = (max(options), min(options))
            return memo[i]

        return max(dfs(i)[0] for i in reversed(range(len(nums))))
