class Solution:
    def bfs(self,row, col, grid, vis, q, delRow, delCol):
        vis[row][col] = 1
        q.append((row,col))
        while q:
            row, col = q.popleft()
            for i in range(0,4):
                nrow = row + delRow[i]
                ncol = col + delCol[i]
                if 0 <= nrow < len(grid) and 0 <= ncol < len(grid[0]) and not vis[nrow][ncol] and grid[nrow][ncol] == '1':
                    vis[nrow][ncol] = 1
                    q.append((nrow,ncol))
    

    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        delRow = [-1,0,1,0]
        delCol = [0,1,0,-1]
        
        vis = [ [0]*m for _ in range(n)]
        q = deque()
        c = 0
        for i in range(n):
            for j in range(m):
                if not vis[i][j] and grid[i][j] == '1':
                    c += 1
                    self.bfs(i, j, grid, vis, q, delRow, delCol)
        return c





       
        