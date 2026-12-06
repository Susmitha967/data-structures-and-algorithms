class Solution:
    def bfs(self,row, col, q, image, ans, newcol, initcol, delRow, delCol):
        ans[row][col] = newcol
        q.append((row,col))
        while q:
            row, col = q.popleft()
            for i in range(0,4):
                nrow = row + delRow[i]
                ncol = col + delCol[i]

                if 0 <= nrow < len(image) and 0 <= ncol < len(image[0]) and image[nrow][ncol] == initcol and not (ans[nrow][ncol] == newcol):
                    ans[nrow][ncol] = newcol
                    q.append((nrow,ncol))   
        
    def floodFill(self, image: list[list[int]], sr: int, sc: int, newColor: int) -> list[list[int]]:
        initCol = image[sr][sc]
        delRow = [-1,0,1,0]
        delCol = [0,1,0,-1]
        q = deque()
        ans = [[]*len(image) for _ in range(len(image[0]))]
        ans = image
        self.bfs(sr,sc,q,image,ans, newColor, initCol, delRow, delCol)
        return ans