
class DataStream(object):

    def __init__(self, value, k):
        self.value = value
        self.k = k
        self.count = 0

    def consec(self, num):
        if num == self.value:
            self.count += 1
        else:
            self.count = 0

        return self.count >= self.k


ds = DataStream(4, 3)
print(ds.consec(4))
print(ds.consec(4))
print(ds.consec(4))
print(ds.consec(3))

ds = DataStream(4, 2)
print(ds.consec(4))
print(ds.consec(4))
print(ds.consec(4))

ds = DataStream(5, 1)
print(ds.consec(5))
print(ds.consec(2))
print(ds.consec(5))

ds = DataStream(7, 3)
print(ds.consec(7))
print(ds.consec(2))
print(ds.consec(7))
print(ds.consec(7))
print(ds.consec(7))
