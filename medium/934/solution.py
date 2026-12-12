class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        d = deque([])
        n = len(grid)

        def dfs(i,j):
            grid[i][j] = 2
            d.append((i,j))
            deltas = [(1,0),(0,1),(-1,0),(0,-1)]
            for di, dj in deltas:
                if 0<=i+di<n and 0<=j+dj<n and grid[i+di][j+dj] == 1:
                    dfs(i+di, j+dj)
        def dummy():
            for i in range(n):
                for j in range(n):
                    if grid[i][j] == 1:
                        dfs(i,j)
                        return
        dummy()
        steps = 0

        while d:
            for _ in range(len(d)):
                i,j = d.popleft()
                deltas = [(1,0),(0,1),(-1,0),(0,-1)]
                for di, dj in deltas:
                    if 0<=i+di<n and 0<=j+dj<n:
                        if grid[i+di][j+dj] == 1:
                            return steps
                        elif grid[i+di][j+dj] == 0:
                            grid[i+di][j+dj] = 2
                            d.append((i+di, j+dj))
            steps +=1
