s = input("Enter string: ")
rev = ""
for ch in s:
    rev = ch + rev
print("Palindrome" if s == rev else "Not Palindrome")
print("This program is written by Soumil Marwah-0231BCA042")