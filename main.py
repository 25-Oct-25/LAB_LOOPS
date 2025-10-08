#using for loop
for num in range(45, 210):
    if num == 100:
        continue   
    if num == 205:
        break      
    print(num)


# using while loop
while True:
    answer = int(input("What is the product of 7 * 24? "))
    if answer == 168:
        print("You answered this question correctly!")
        break
    else:
        print("Your answer is wrong, try again..")
