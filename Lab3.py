# For Loop: 
for num in range(45, 211):
    if num == 100:
        continue  
    if num == 205:
        break     
    print(num)

# While Loop: 
while True:
    answer = input("What is the product of 7 * 24? ")
    if answer.isdigit():
        if int(answer) == 7 * 24:
            print("You answered this Question correctly")
            break
        else:
            print("Your Answer is wrong, try again..")
    else:
        print("Please enter a valid number")
