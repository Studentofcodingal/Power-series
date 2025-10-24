# Power series program

# Take input from user
x = float(input("Enter the value of x: "))
n = int(input("Enter the number of terms: "))

# Initialize sum
total = 0

print("\nPower Series:")

for i in range(n + 1):
    term = x ** i
    print(term, end="  ")
    total = total + term

print("\n\nSum of the series =", total)
