
class Solution(object):

    def maxEnvelopes(self, envelopes):
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        tails = []
        for _, h in envelopes:
            lo, hi = 0, len(tails)

            while lo < hi:
                mid = (lo + hi) // 2

                if tails[mid] < h:
                    lo = mid + 1
                else:
                    hi = mid

            if lo == len(tails):
                tails.append(h)
            else:
                tails[lo] = h

        return len(tails)


s = Solution()

print(s.maxEnvelopes([[5, 4], [6, 4], [6, 7], [2, 3]]))
print(s.maxEnvelopes([[1, 1], [1, 1], [1, 1]]))
print(s.maxEnvelopes([[1, 2], [2, 3], [3, 4], [4, 5]]))
print(s.maxEnvelopes([[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]))
print(s.maxEnvelopes([[2, 100], [3, 200], [4, 300], [5, 500]]))
print(s.maxEnvelopes([[1, 5], [2, 4], [3, 3], [4, 2]]))
print(s.maxEnvelopes([[1, 1]]))
