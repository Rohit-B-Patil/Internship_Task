# % 10 → Extract the last digit.
# * 10 + digit → Build the reversed number.
# // 10 → Remove the last digit.

num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)
