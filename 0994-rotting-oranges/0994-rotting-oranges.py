class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        vis = [[0]*len(grid[0]) for _ in range(len(grid))]
        q = deque()
        cntFresh = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    vis[i][j] = 2
                    q.append((i,j,0))
                else:
                    vis[i][j] = 0
                if grid[i][j] == 1:
                    cntFresh += 1
        
        tm = 0;cnt = 0
        delrow = [-1,0,1,0]
        delcol = [0,1,0,-1]
        while q:
            row, col,sec = q.popleft()
            tm = max(tm,sec)
            

            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if 0 <= nrow < len(grid) and 0 <= ncol < len(grid[0]) and not vis[nrow][ncol] and grid[nrow][ncol] == 1:
                    vis[nrow][ncol] = 2
                    q.append((nrow,ncol,sec+1))
                    cnt += 1
            
        if cnt == cntFresh:
            return tm
        return -1

                    