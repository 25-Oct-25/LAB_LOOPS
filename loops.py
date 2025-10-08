#==========for==========#

for i in range(45,211):
    if i == 100:
        continue
    elif i == 206:
        break
    print(i)


#==========while==========#

correct_answer = "168"

while True:
    user_input = input("what is the product of 7 * 24 ? ")
    if user_input == correct_answer:
        print("You answered this Question correctly")
        break
    else:
        print("Your Answer is wrong try again..")