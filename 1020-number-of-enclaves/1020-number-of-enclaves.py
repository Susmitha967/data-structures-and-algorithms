class Solution:
    def dfs(self,row,col,vis,grid):
        delrow = [0,-1,0,1]
        delcol = [1,0,-1,0] 
        vis[row][col] = 1
        for i in range(0,4):
            nrow = row + delrow[i]
            ncol = col + delcol[i]
            if 0 <= nrow < len(grid) and 0 <= ncol < len(grid[0]) and grid[nrow][ncol] == 1 and not vis[nrow][ncol]:
                self.dfs(nrow,ncol,vis,grid)
        
    def numEnclaves(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        vis = [[0]*m for _ in range(n)]
        q = deque()
        for i in range(0,n):
            if grid[i][0] == 1:
                self.dfs(i,0,vis,grid)
            if grid[i][m-1] == 1:
                self.dfs(i,m-1,vis,grid)
        for j in range(0,m):
            if grid[0][j]:
                self.dfs(0,j,vis,grid)
            if grid[n-1][j]:
                self.dfs(n-1,j,vis,grid)
       
        c = 0
        for i in range(n):
            for j in range(m):
                if not vis[i][j] and grid[i][j] == 1:
                    c += 1
        return c
    
        
        
            
