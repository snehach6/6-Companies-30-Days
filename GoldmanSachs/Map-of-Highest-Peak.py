
class Solution(object):

    def highestPeak(self, isWater):
        m = len(isWater)
        n = len(isWater[0])
        height = [[-1] * n for _ in range(m)]
        queue = []

        for r in range(m):
            for c in range(n):
                if isWater[r][c] == 1:
                    height[r][c] = 0
                    queue.append((r, c))

        head = 0
        dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while head < len(queue):
            r, c = queue[head]
            head += 1
            cur_h = height[r][c]

            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n and height[nr][nc] == -1:
                    height[nr][nc] = cur_h + 1
                    queue.append((nr, nc))

        return height


s = Solution()

print(s.highestPeak([[0, 1], [0, 0]]))

print(s.highestPeak([[0, 0, 1], [1, 0, 0], [0, 0, 0]]))

print(s.highestPeak([[1]]))

print(s.highestPeak([[1, 1], [1, 1]]))

print(s.highestPeak([[0, 1, 0, 0, 0]]))

print(s.highestPeak([[0, 0], [0, 1]]))
