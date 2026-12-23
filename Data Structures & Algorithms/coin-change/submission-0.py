class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(cash):
            if cash == 0:
                return 0
            elif cash in memo:
                return memo[cash]
            elif cash < 0:
                return float('inf')

            best = float('inf')
            for coin in coins:
                best = min(best, 1 + dfs(cash - coin))

            memo[cash] = best
            return best
    
        res = dfs(amount)
        return res if res != float('inf') else -1