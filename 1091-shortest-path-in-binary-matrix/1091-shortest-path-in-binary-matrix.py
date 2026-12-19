class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid);m = len(grid[0])
        dist = [[float('inf')]*m for _ in range(n)]
        q = deque()
        q.append((0,0,0))
        if grid[0][0] == 1 or grid[n-1][m-1] == 1:
            return -1
        delrow = [-1, -1, -1, 0, 0, 1, 1, 1]
        delcol = [-1,  0,  1,-1, 1,-1, 0, 1]
        dist[0][0] = 0

        while q:
            steps, row, col = q.popleft()
            if row == n-1 and col == m-1:
                return steps + 1

            print(steps,row,col)
            for i in range(8):
                nrow = row + delrow[i] 
                ncol = col + delcol[i]
                
                
                if 0 <= nrow < n and 0 <= ncol < m and grid[nrow][ncol] == 0 and steps + 1 < dist[nrow][ncol]:
                    dist[nrow][ncol] = steps + 1
                    q.append((steps+1,nrow,ncol))    
        return -1