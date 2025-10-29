def decorator(func):
    def wrapper(x):
        print("Square is", func(x))
    return wrapper

@decorator
def calc(n):
    return n * n

calc(5)
print("This program is written by Soumil Marwah-0231BCA042")