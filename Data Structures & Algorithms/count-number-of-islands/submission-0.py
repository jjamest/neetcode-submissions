class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        stack = [] # (x,y)
        visited = [[False] * n for _ in range(m)]

        numIslands = 0;

        for r in range(0, m):
            for c in range(0, n):
                if grid[r][c] == '0' or visited[r][c]:
                    continue;
                
                stack.append((r, c))
                while len(stack):
                    x, y = stack.pop()
                    if grid[x][y] == '1':
                        if x-1>=0 and not visited[x-1][y] and grid[x-1][y]=='1':
                            stack.append((x-1,y))
                            visited[x-1][y]=True
                        if x+1<m and not visited[x+1][y] and grid[x+1][y]=='1':
                            stack.append((x+1,y))
                            visited[x+1][y]=True
                        if y-1>=0 and not visited[x][y-1] and grid[x][y-1]=='1':
                            stack.append((x,y-1))
                            visited[x][y-1]=True
                        if y+1<n and not visited[x][y+1] and grid[x][y+1]=='1':
                            stack.append((x,y+1))
                            visited[x][y+1]=True
                if not len(stack):
                    numIslands += 1

        return numIslands;
