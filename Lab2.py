number=range(45,210)
for i in range(45,210):
    if (i==100):
        continue
    elif (i==205):
        break
    print(i)

calc="what is the product of 7 * 24 ? "
while int(input(calc))!=168:
    print("Your Answer is wrong try again..")
    
else:  
    print("You answered this Question correctly")  
   



