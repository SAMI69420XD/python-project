class Count:
    def __init__(self, limit):
        self.i = 1
        self.limit = limit
    def __iter__(self):
        return self
    def __next__(self):
        if self.i <= self.limit:
            val = self.i
            self.i += 1
            return val
        else:
            raise StopIteration

for num in Count(5):
    print(num)

print("This program is written by Soumil Marwah-0231BCA042")