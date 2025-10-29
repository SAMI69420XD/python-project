x = 10
def outer():
    global x
    x = 20
    def inner():
        print("Inner x:", x)
    inner()
outer()
print("Outer x:", x)
print("This program is written by Soumil Marwah-0231BCA042")