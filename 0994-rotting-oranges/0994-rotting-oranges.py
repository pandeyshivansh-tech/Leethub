class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        def orange(grid):
            m, n = len(grid), len(grid[0])
            minutes = 0
            fresh = 0
            q = deque()
            for i in range(m):
                for j in range(n):
                    if grid[i][j]==2:
                        q.append((i,j))
                    elif grid[i][j]==1:
                        fresh+=1
            while q and fresh>0:
                size = len(q)
                for _ in range(size):
                    r, c = q.popleft()
                    for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                        nr = r + dr
                        nc = c + dc
                        if 0<=nr<m and 0<=nc<n and grid[nr][nc]==1:
                            grid[nr][nc]=2
                            fresh -= 1
                            q.append((nr, nc))
                minutes+=1
            if fresh==0:
                return minutes
            else:
                return -1
        return orange(grid)
