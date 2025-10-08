# LAB_LOOPS

# 1) Using range(), and print the elements. Skip the number 100 and break the loop at 205
numbers=range(45,210)
for num in numbers:
    if num==100:
        continue
    elif num==205:
        break
    print(num)

print("-"*30)

# 2) Using a while loop and input 
while True:
    answer= int(input("what is the product of 7 * 24 ?"))
    if answer == 7*24:
        print("You answered this Question correctly")
        break
    else:
        print("Your Answer is wrong try again..")
        