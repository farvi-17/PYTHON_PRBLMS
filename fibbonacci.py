n = int(input("Enter the number of terms: "))

prev1 = 0
prev2 = 1

if n >= 1:
    print(prev1, end=" ")

if n >= 2:
    print(prev2, end=" ")

for i in range(2, n):
    next = prev1 + prev2
    print(next, end=" ")
    prev1 = prev2
    prev2 = next