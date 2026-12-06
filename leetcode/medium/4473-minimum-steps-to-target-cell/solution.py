from collections import deque
class Solution(object):
    def minStepsToTarget(self, grid, target):
        m = len(grid)
        n = len(grid[0]) if m else 0
        t1 , t2 = target

        dirs = [(1,-1,0), (2,0,1), (4,1,0), (8,0,-1)]
        dist = [[-1]*n for _ in range(m)]
        q = deque()

        for i in range(m):
            for j in range(n):
                mask = grid[i][j]
                is_enter = False
                if i == 0 and (mask & 1):
                    is_enter = True
                if i == m-1 and (mask & 4):
                    is_enter = True
                if j == 0 and (mask & 8):
                    is_enter = True
                if j == n-1 and (mask & 2):
                    is_enter = True
                if is_enter :
                    dist[i][j] = 1
                    q.append((i,j))

        while q:
            i,j = q.popleft()
            if i == t1 and j == t2:
                return dist[i][j]
            mask = grid[i][j]

            for a,b,c in dirs:
                if mask & a:
                    e =  b + i 
                    f= j + c
                    if 0 <= e < m and 0 <= f < n and dist[e][f] == -1:
                        dist[e][f] = dist[i][j] + 1
                        q.append((e,f))

        return dist[t1][t2]
                    
                    