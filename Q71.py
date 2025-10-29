for num in range(100, 500):
    s = sum(int(d) ** 3 for d in str(num))
    if s == num:
        print(num)
print("This program is written by Soumil Marwah-0231BCA042")