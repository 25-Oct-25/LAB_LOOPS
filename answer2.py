while True:
    user = input("what is the product of 7 * 24 ? ")
    
    if user.isdigit() and int(user) == 168:   
        print("your answer is correct")
        break
    else:
        print("your answer is wrong..")
