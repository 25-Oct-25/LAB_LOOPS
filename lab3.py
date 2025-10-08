
# 1 Using range()

for i in range(45, 210):
    if i == 100:
        continue        # Skip 100
    if i == 205:
        break           # Stop in number 205
    print(i, end=' ')


# 2 Using while loop and input

while True:
    user_answer = int(input("\nWhat is the product of 7 * 24? "))
    if user_answer == 168:
        print("You answered this Question correctly")
        break
    else:
        print("Your Answer is wrong, try again..")