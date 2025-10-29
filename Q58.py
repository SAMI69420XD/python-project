while True:
    print("\n1.Add 2.Sub 3.Mul 4.Div 5.Exit")
    ch = int(input("Enter choice: "))
    if ch == 5:
        break
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    if ch == 1:
        print("Sum =", a + b)
    elif ch == 2:
        print("Diff =", a - b)
    elif ch == 3:
        print("Prod =", a * b)
    elif ch == 4:
        print("Div =", a / b)
    else:
        print("Invalid")
print("This program is written by Soumil Marwah-0231BCA042")