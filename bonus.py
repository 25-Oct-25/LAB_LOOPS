
# Sum of Even Numbers function

def sum_evennumbers():
    user_Number = int(input("\nEnter a positive integer: "))

    # Must be the number bigger than 0 
    if user_Number <= 0:
        print("Please enter a number bigger than 0")
        return sum_evennumbers()  # If user not enter a number biger than 0 will return

    total = 0 

    # for in range +1
    for num in range(1, user_Number + 1):
        if num % 2 == 0:   # If number is even number
            total += num

    print(f"The sum of even numbers between 1 and {user_Number} is {total}.")


# Function call
sum_evennumbers()