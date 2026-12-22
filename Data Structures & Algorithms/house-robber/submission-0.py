class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        m = [0] * n

        for i in range(0, n):
            if i == 0:
                m[i] = nums[i]
            elif i == 1:
                m[i] = max(nums[i], nums[i - 1])
            else:
                m[i] = max(m[i - 1], m[i - 2] + nums[i])
        
        return m[n-1]