# Bonus
# Sum of Even Numbers

# to store the sum of even numbers
total=0

end_num = int(input("Enter a positive integer: "))

# Create a range from 1 to the entered number (inclusive)
number = range(1,end_num+1)


# Loop through all numbers in the range
for num in number:
    if num % 2 ==0: # Check if the number is even
        total+=num  # Add the even number to the total

print("-"*20)
print(f"The sum of even numbers between 1 and {end_num} is {total}.")