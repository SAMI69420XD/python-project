def fib_nonrec(n):
    a, b = 0, 1
    while a <= n:
        print(a, end=" ")
        a, b = b, a + b
print("\nNon-recursive:")
fib_nonrec(20)

def fib_rec(a, b, n):
    if a <= n:
        print(a, end=" ")
        fib_rec(b, a + b, n)
print("\nRecursive:")
fib_rec(0, 1, 20)
print("\nThis program is written by Soumil Marwah-0231BCA042")