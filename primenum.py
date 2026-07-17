import math

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")
else:
    isPrime = True

    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            isPrime = False
            break

    if isPrime:
        print("Prime Number")
    else:
        print("Not a Prime Number")