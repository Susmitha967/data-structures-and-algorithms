class Solution:
    def dfs(self,node, adjLs, vis):
        vis[node] = 1
        for it in adjLs[node]:
            if not vis[it]:
                self.dfs(it,adjLs,vis)
        
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        adjLs = [ [] for _ in range(len(isConnected))]
        for i in range(len(isConnected)):
            for j in range(len(isConnected[0])):
                if isConnected[i][j] == 1:
                    adjLs[i].append(j)
                    adjLs[j].append(i)
        
        n = len(isConnected)
        vis = [0]*n;c = 0
        for i in range(n):
            if not vis[i]:
                self.dfs(i, adjLs, vis)
                c += 1
        return c
        