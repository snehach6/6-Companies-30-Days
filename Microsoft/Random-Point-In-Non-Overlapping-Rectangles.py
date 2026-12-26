obj = Solution([[1, 1, 5, 5]])
print(obj.pick() in [[x, y] for x in range(1, 6) for y in range(1, 6)])

obj = Solution([[1, 1, 2, 2], [10, 10, 12, 12]])
for i in range(5):
    point = obj.pick()
    print(point)

obj = Solution([[-2, -2, 2, 2]])
for i in range(5):
    point = obj.pick()
    print(point)

obj = Solution([[1, 1, 1, 1]])
print(obj.pick())

obj = Solution([[0, 0, 2, 2], [5, 5, 6, 6], [10, 10, 12, 12]])
for i in range(5):
    point = obj.pick()
    print(point)