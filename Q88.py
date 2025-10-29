# Method Overloading (using default args)
class Math:
    def add(self, a, b=0, c=0):
        return a + b + c

m = Math()
print(m.add(2))
print(m.add(2, 3))
print(m.add(2, 3, 4))

# Method Overriding
class A:
    def show(self):
        print("Class A")
class B(A):
    def show(self):
        print("Class B")

obj = B()
obj.show()
print("This program is written by Soumil Marwah-0231BCA042")