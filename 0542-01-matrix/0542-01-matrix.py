class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        n = len(mat)
        m = len(mat[0])
        vis = [[0]*m for _ in range(n)]
        dist = [[0]*m for _ in range(n)]
        q = deque()
        for i in range(n):
            for j in range(m):
                if mat[i][j] == 0:
                    q.append((i,j,0))
                    vis[i][j] = 1
        
        delrow = [-1,0,1,0]
        delcol = [0,1,0,-1]
        while q:
            row,col,steps = q.popleft()
            dist[row][col] = steps
            
            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if 0 <= nrow < n and 0 <= ncol < m and not vis[nrow][ncol]:
                    vis[nrow][ncol] = 1
                    q.append((nrow,ncol,steps+1))
        
        return dist