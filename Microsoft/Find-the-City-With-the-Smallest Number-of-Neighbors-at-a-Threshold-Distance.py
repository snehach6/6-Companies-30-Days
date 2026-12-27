class Solution(object):

    def findTheCity(self, n, edges, distanceThreshold):
        INF = 10**9
        dist = [[INF] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0

        for u, v, w in edges:
            if w < dist[u][v]:
                dist[u][v] = w
            if w < dist[v][u]:
                dist[v][u] = w

        for k in range(n):
            for i in range(n):
                dik = dist[i][k]
                if dik == INF:
                    continue
                for j in range(n):
                    cand = dik + dist[k][j]
                    if cand < dist[i][j]:
                        dist[i][j] = cand

        best_city = -1
        best_count = n + 1

        for i in range(n):
            cnt = 0
            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    cnt += 1
            if cnt <= best_count:
                best_count = cnt
                best_city = i

        return best_city


sol = Solution()

print(sol.findTheCity(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4))
print(sol.findTheCity(5, [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], 2))
print(sol.findTheCity(3, [[0, 1, 2], [1, 2, 2]], 2))
print(sol.findTheCity(4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]], 1))
print(sol.findTheCity(5, [], 10))
print(sol.findTheCity(2, [[0, 1, 5]], 4))
print(sol.findTheCity(2, [[0, 1, 5]], 5))
print(sol.findTheCity(4, [[0, 1, 2], [0, 1, 1], [2, 3, 2]], 2))