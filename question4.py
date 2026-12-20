import math

rows = int(input("Enter the number of rows: "))

for n in range(rows):
    # Print leading spaces to shape the triangle
    print(" " * (rows - n - 1), end="")

    # Compute and print each entry using C(n, k) = n! / (k! * (n - k)!)
    for k in range(n + 1):
        value = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
        print(value, end=" ")

    print()