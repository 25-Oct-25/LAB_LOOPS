num:int= range(45,210)
for i in num:
    if i == 100:
        continue
    elif i==205:
     break
    print(i)

phrase:str = "What is the result of 7*24? "

while input(phrase) != "168":
    print("Your Answer is wrong try again..")

else:
   print("You answered this Question correctly!")
