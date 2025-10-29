def squares(n):
    for i in range(1, n + 1):
        yield i * i

for s in squares(5):
    print(s)

print("This program is written by Soumil Marwah-0231BCA042")