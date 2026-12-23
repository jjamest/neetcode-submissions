class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = {}

        def dfs(i):
            if i == n:
                return 1
            elif s[i] == "0":
                return 0
            elif i in memo:
                return memo[i]

            total = dfs(i + 1)
            if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
                total += dfs(i + 2)
            memo[i] = total
            return total
        
        return dfs(0)