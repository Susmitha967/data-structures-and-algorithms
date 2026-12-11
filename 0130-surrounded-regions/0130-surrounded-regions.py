class Solution:
    
        
    def solve(self, grid: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        n = len(grid)
        m = len(grid[0])
        vis = [[0]*m for _ in range(n)]
        q = deque()
        for i in range(n):
            for j in range(m):
                if i == 0 or i == n-1 or j == 0 or j == m-1:
                    if grid[i][j] == 'O':
                        vis[i][j] = 1
                        q.append((i,j))
        delrow = [-1,0,1,0]
        delcol = [0,1,0,-1]
        while q:
            row,col = q.popleft()
            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if 0 <= nrow < n and 0 <= ncol < m and grid[nrow][ncol] == 'O' and not vis[nrow][ncol]:
                    q.append((nrow,ncol))
                    vis[nrow][ncol] = 1

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 'O' and not vis[i][j]:
                    grid[i][j] = 'X' 
        