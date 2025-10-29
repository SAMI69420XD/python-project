month = input("Enter month: ").lower()
if month in ["dec", "jan", "feb"]:
    print("Winter")
elif month in ["mar", "apr", "may"]:
    print("Summer")
elif month in ["jun", "jul", "aug"]:
    print("Rainy")
else:
    print("Autumn")

print("This program is written by Soumil Marwah-0231BCA042")