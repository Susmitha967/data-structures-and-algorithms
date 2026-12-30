class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        
        adj = [[] for _ in range(n)]
        for u,v,w in flights: 
            adj[u].append((v,w))
        q = deque()
        dist = [float('inf')]*n
        q.append((0,src,0))
        dist[src] = 0
        while q:
            stops,node,distance = q.popleft()

            if stops > k:
                continue

            for adjNode, w in adj[node]:
                # newCost = distance + w
                if distance + w < dist[adjNode]:
                    dist[adjNode] = w + distance
                    q.append((stops+1,adjNode,w + distance))
                
        if dist[dst] == float('inf'):
            return -1
        return dist[dst]

