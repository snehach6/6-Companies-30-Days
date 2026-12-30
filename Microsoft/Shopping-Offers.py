class Solution(object):
    def shoppingOffers(self, price, special, needs):
        n = len(price)
        memo = {}

        def dfs(rem):
            if rem in memo:
                return memo[rem]

            best = 0
            for i in range(n):
                best += rem[i] * price[i]

            for offer in special:
                nxt = []
                valid = True

                for i in range(n):
                    left = rem[i] - offer[i]

                    if left < 0:
                        valid = False
                        break

                    nxt.append(left)

                if valid:
                    cand = offer[n] + dfs(tuple(nxt))

                    if cand < best:
                        best = cand

            memo[rem] = best
            return best

        return dfs(tuple(needs))


sol = Solution()

print(sol.shoppingOffers(
    [2, 5],
    [[3, 0, 5], [1, 2, 10]],
    [3, 2]
))

print(sol.shoppingOffers(
    [2, 3, 4],
    [[1, 1, 0, 4], [2, 2, 1, 9]],
    [1, 2, 1]
))

print(sol.shoppingOffers(
    [2, 3],
    [[1, 1, 3], [2, 0, 2]],
    [2, 1]
))

print(sol.shoppingOffers(
    [3, 4],
    [],
    [2, 3]
))

print(sol.shoppingOffers(
    [5],
    [[2, 4], [3, 5]],
    [4]
))

print(sol.shoppingOffers(
    [1, 2, 3],
    [[1, 1, 1, 5]],
    [0, 0, 0]
))

print(sol.shoppingOffers(
    [2, 5],
    [[1, 1, 3], [2, 2, 8]],
    [0, 2]
))