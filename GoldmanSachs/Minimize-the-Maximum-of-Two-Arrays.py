class Solution(object):

  def minimizeSet(self, divisor1, divisor2, uniqueCnt1, uniqueCnt2):
    def gcd(a, b):
      while b:
        a, b = b, a % b
      return a

    lcm = divisor1 * divisor2 // gcd(divisor1, divisor2)

    def can_fit(x):
      only1 = x - x // divisor1
      only2 = x - x // divisor2
      both = x - x // lcm
      return (
          only1 >= uniqueCnt1
          and only2 >= uniqueCnt2
          and both >= uniqueCnt1 + uniqueCnt2
      )

    lo, hi = 1, (uniqueCnt1 + uniqueCnt2) * 2
    while lo < hi:
      mid = (lo + hi) // 2
      if can_fit(mid):
        hi = mid
      else:
        lo = mid + 1
    return lo
            
        
# Test Cases

solution = Solution()

print("Test Case 1:", solution.minimizeSet(2, 7, 1, 3))
print("Test Case 2:", solution.minimizeSet(3, 5, 2, 1))
print("Test Case 3:", solution.minimizeSet(2, 4, 8, 2))