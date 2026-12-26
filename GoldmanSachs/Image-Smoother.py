
class Solution(object):

    def imageSmoother(self, img):
        m = len(img)
        n = len(img[0])
        res = [[0] * n for _ in range(m)]

        for r in range(m):
            for c in range(n):
                total = 0
                count = 0

                for nr in range(r - 1, r + 2):
                    for nc in range(c - 1, c + 2):
                        if 0 <= nr < m and 0 <= nc < n:
                            total += img[nr][nc]
                            count += 1

                res[r][c] = total // count

        return res


s = Solution()

print(s.imageSmoother([[1, 1, 1], [1, 0, 1], [1, 1, 1]]))

print(s.imageSmoother([[100, 200, 100], [200, 50, 200], [100, 200, 100]]))

print(s.imageSmoother([[5]]))

print(s.imageSmoother([[1, 2], [3, 4]]))

print(s.imageSmoother([[1, 2, 3, 4]]))

print(s.imageSmoother([[1], [2], [3], [4]]))

print(s.imageSmoother([[0, 0, 0], [0, 0, 0], [0, 0, 0]]))
