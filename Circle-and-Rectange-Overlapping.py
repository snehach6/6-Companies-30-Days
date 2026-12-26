
class Solution(object):

    def checkOverlap(self, radius, xCenter, yCenter, x1, y1, x2, y2):
        if xCenter < x1:
            cx = x1
        elif xCenter > x2:
            cx = x2
        else:
            cx = xCenter

        if yCenter < y1:
            cy = y1
        elif yCenter > y2:
            cy = y2
        else:
            cy = yCenter

        dx = xCenter - cx
        dy = yCenter - cy

        return dx * dx + dy * dy <= radius * radius


s = Solution()

print(s.checkOverlap(1, 0, 0, 1, -1, 3, 1))
print(s.checkOverlap(1, 0, 0, -1, 0, 0, 1))
print(s.checkOverlap(1, 1, 1, -1, -1, 1, 1))
print(s.checkOverlap(2, 0, 0, 2, 2, 4, 4))
print(s.checkOverlap(3, 0, 0, 1, 1, 2, 2))
print(s.checkOverlap(1, 0, 0, 2, 2, 3, 3))
print(s.checkOverlap(5, 3, 3, 0, 0, 2, 2))
