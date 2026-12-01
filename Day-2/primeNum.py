
num = int(input("Enter number: "))

if num <= 1:
    print("Number in not prime")

else:
    for i in range(2, num):
        if (num % i == 0):
            print("Number is not prime")
            break
    else:
        print("Number is prime")
