class Solution:
    def rob(self, nums: List[int]) -> int:
        def linear_rob(houses):
            n = len(houses)

            if n == 0:
                return 0

            m = [0] * n
            for i in range(n):
                if i == 0:
                    m[i] = houses[i]
                elif i == 1:
                    m[i] = max(houses[i], houses[i - 1])
                else:
                    m[i] = max(m[i - 1], m[i - 2] + houses[i])
                
            return m[n - 1]
        
        return max(nums[0], linear_rob(nums[:-1]), linear_rob(nums[1:]))