class Solution:
    def dfs(self,row, col, image, ans, newcol, initcol, delRow, delCol):
        ans[row][col] = newcol
        
        for i in range(0,4):
            nrow = row + delRow[i]
            ncol = col + delCol[i]

            if 0 <= nrow < len(image) and 0 <= ncol < len(image[0]) and image[nrow][ncol] == initcol and not (ans[nrow][ncol] == newcol):
                    ans[nrow][ncol] = newcol
                    self.dfs(nrow,ncol,image,ans,newcol,initcol,delRow,delCol)   
        
    def floodFill(self, image: list[list[int]], sr: int, sc: int, newColor: int) -> list[list[int]]:
        initCol = image[sr][sc]
        delRow = [-1,0,1,0]
        delCol = [0,1,0,-1]
        
        ans = [[]*len(image) for _ in range(len(image[0]))]
        ans = image
        self.dfs(sr,sc,image,ans, newColor, initCol, delRow, delCol)
        return ans