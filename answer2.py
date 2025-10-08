while True:
    user = input("What is the product of 7 * 24 ? ")
    
    if user.isdigit() and int(user) == 168:   
        print("You answered this Question correctly")
        break
    else:
        print("Your Answer is wrong, try again..")
