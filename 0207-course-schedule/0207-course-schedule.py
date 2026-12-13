
from collections import deque
from typing import List


class Solution:
    def canFinish(self, V: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(V)]
        for i in range(len(prerequisites)):
            adj[prerequisites[i][0]].append(prerequisites[i][1])

        indegree = [0]*V
        for i in range(V):
            for it in adj[i]:
                indegree[it] += 1
    
        q = deque()
        for i in range(V):
            if indegree[i] == 0:
                q.append(i)
        
        cnt = 0
        while q:
            node = q.popleft()
            cnt += 1


            for it in adj[node]:
                indegree[it] -= 1
                if indegree[it] == 0:
                    q.append(it)

        if cnt == V:
            return True
        return False
        