class Solution:
    def dfs(self,node,vis,pathVis,adj,check):
        vis[node] = 1
        pathVis[node] = 1
        check[node] = 0
        for it in adj[node]:
            if not vis[it]:
                # check[it] = 0
                if(self.dfs(it,vis,pathVis,adj,check)):
                    return True
            elif pathVis[it]:
                # check[it] = 0
                return True
        check[node] = 1
        pathVis[node] = 0
        return False

    def eventualSafeNodes(self, edges: list[list[int]]) -> list[int]:
        V = len(edges)
        vis = [0]*V
        pathVis = [0]*V
        check = [0]*V
        for i in range(len(edges)):
            if not vis[i]:
                self.dfs(i,vis,pathVis,edges,check)

        safeNodes = []
        for i in range(len(edges)):
            if check[i] == 1:
                safeNodes.append(i)
        return safeNodes