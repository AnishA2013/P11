n = int(input("Enter a base number to be powered: "))
p = int(input("Enter the power to which the base number is to be raised: "))
sum = 0


for i in range(1, n+1):
    sum =(i**p)

print(f"The calculation of {n} to the power of {p} is: {sum}")