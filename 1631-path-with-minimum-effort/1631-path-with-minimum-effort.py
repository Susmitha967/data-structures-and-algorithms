import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        pq =[]
        n = len(heights);m = len(heights[0])
        dist = [[float('inf')]*m for _ in range(n)]
        heapq.heappush(pq,(0,0,0))
        dist[0][0] = 0
        delrow = [-1,0,1,0]
        delcol = [0,1,0,-1]
        while pq:
            diff, row, col = heapq.heappop(pq)
            if row == n-1 and col == m-1:
                return diff

            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if 0 <= nrow < n and 0 <= ncol < m:
                    newdiff = max(abs(heights[nrow][ncol] - heights[row][col]),diff)
                    if newdiff < dist[nrow][ncol]:
                        dist[nrow][ncol] = newdiff
                        heapq.heappush(pq,(newdiff,nrow,ncol))
        return -1
