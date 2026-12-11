class Solution:
    def dfs(self,node,col,parent,vis,graph,color):
        vis[node] = 1
        color[node] = col 
        for it in graph[node]:
            if not vis[it]:
                if (self.dfs(it,(not col),node,vis,graph,color) == False):
                    return False
            elif color[it] == col:
                return False
        return True 
    def isBipartite(self, graph: list[list[int]]) -> bool:
        vis = [0]*len(graph)
        color = [-1]*len(graph)
        for i in range(len(graph)):
            if not vis[i]:
                if(self.dfs(i,0,-1,vis,graph,color) == False):
                    return False
        return True
    