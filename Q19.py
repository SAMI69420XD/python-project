def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

leap_years = [y for y in range(1, 2026) if is_leap(y)]
print("Leap years from 1 to 2025:", leap_years)
print("Total count:", len(leap_years))
print("This program is written by Soumil Marwah-0231BCA042")