from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@decorator
def show():
    """Shows message"""
    print("Hello")

show()
print(show.__name__)
print(show.__doc__)
print("This program is written by Soumil Marwah-0231BCA042")