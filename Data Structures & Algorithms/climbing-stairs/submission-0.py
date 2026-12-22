class Solution:
    def climbStairs(self, n: int) -> int:
        m = [0] * (n + 1)

        for i in range(1, n + 1):
            if i == 1:
                m[i] = 1
            elif i == 2:
                m[i] = 2
            else:
                m[i] = m[i-1] + m[i-2]

        return m[n]