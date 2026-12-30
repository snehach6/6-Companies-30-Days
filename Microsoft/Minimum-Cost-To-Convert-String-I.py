class Solution(object):
    def minimumCost(self, source, target, original, changed, cost):
        INF = 10**9
        dist = [[INF] * 26 for _ in range(26)]

        for i in range(26):
            dist[i][i] = 0

        for o, c, w in zip(original, changed, cost):
            u = ord(o) - 97
            v = ord(c) - 97
            if w < dist[u][v]:
                dist[u][v] = w

        for k in range(26):
            for i in range(26):
                for j in range(26):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        total = 0

        for s, t in zip(source, target):
            if s != t:
                d = dist[ord(s) - 97][ord(t) - 97]
                if d >= INF:
                    return -1
                total += d

        return total


sol = Solution()

print(sol.minimumCost(
    "abcd", "acbe",
    ["a", "b", "c", "c", "e", "d"],
    ["b", "c", "b", "e", "b", "e"],
    [2, 5, 5, 1, 2, 20]
))

print(sol.minimumCost(
    "aaaa", "bbbb",
    ["a", "c"],
    ["c", "b"],
    [1, 2]
))

print(sol.minimumCost(
    "abcd", "abcd",
    [],
    [],
    []
))

print(sol.minimumCost(
    "a", "z",
    ["a"],
    ["b"],
    [5]
))

print(sol.minimumCost(
    "abc", "bcd",
    ["a", "b", "c"],
    ["b", "c", "d"],
    [1, 2, 3]
))

print(sol.minimumCost(
    "aaa", "bbb",
    ["a", "a"],
    ["b", "b"],
    [10, 3]
))

print(sol.minimumCost(
    "abc", "ddd",
    ["a", "b"],
    ["d", "d"],
    [2, 3]
))