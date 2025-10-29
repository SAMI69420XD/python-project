x, y, z = 1, 2, 3
print("Before swap: x =", x, ", y =", y, ", z =", z)

# Method 1: Using temp
temp = x
x = y
y = z
z = temp
print("After swap using temp: x =", x, ", y =", y, ", z =", z)

# Method 2: Using tuple unpacking
x, y, z = y, z, x
print("After swap using tuple unpacking: x =", x, ", y =", y, ", z =", z)
# Method 3: Using arithmetic operations
x = x + y + z
y = x - (y + z)
z = x - (y + z)
x = x - (y + z)
print("After swap using arithmetic: x =", x, ", y =", y, ", z =", z)
print("This program is written by Soumil Marwah-0231BCA042")