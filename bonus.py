positiveNumber:int =int(input("Enter a positive integer:"))
sumEven = 0 

for n in range(1 , positiveNumber+1): # add 1 because the end is exclusive.
    if n % 2 == 0: # used remainder division to even number
        sumEven += n # mean sumEven=sumEven+n where n is all even numbers in loop

print(f"The sum of even numbers between 1 and {positiveNumber} is {sumEven}.")
