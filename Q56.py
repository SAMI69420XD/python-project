def gen1():
    for i in range(3):
        yield i

def gen2():
    for j in range(3, 6):
        yield j

for num in gen1():
    print(num)
for num in gen2():
    print(num)
print("This program is written by Soumil Marwah-0231BCA042")