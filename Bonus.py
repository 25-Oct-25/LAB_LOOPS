
Number = int(input("Enter a positive number: "))
sum = 0

if Number < 0:
    print("Invalid input! Please enter a positive number.")
else:
    for i in range(1, Number + 1):
        
        sum = sum + i
    print("The sum of the first", Number, "natural numbers is:", sum)
        
