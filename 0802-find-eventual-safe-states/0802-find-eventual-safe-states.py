class Solution:
    

    def eventualSafeNodes(self, edges: list[list[int]]) -> list[int]:
        V = len(edges)
        vis = [0]*V
        adjRev = [[] for _ in range(V)]
        indegree = [0]*V
        for i in range(V):
            for it in edges[i]:
                adjRev[it].append(i)
                indegree[i] += 1
        
        q = deque()
        for i in range(V):
            if indegree[i] == 0:
                q.append(i)
        safeNodes = []
        while q:
            node = q.popleft()
            safeNodes.append(node)
            for it in adjRev[node]:
                indegree[it] -= 1
                if indegree[it] == 0:
                    q.append(it)
            
        return sorted(safeNodes)

            