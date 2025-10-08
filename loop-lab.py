#using range
for number in range (45,210):
    if number == 100:
        continue
    if number == 205:
        break
    print(number)
print("The loop ends here")

#using range in other way
number = range (45,210)
for i in number:
    if i == 100:
        continue
    if i == 205:
        break
    print(i)
print("The second loop end here")

print("-"*10)
userInput ="What is the product of 7 * 24"

while  input(userInput) != "168":
    print("Your Answer is wrong try again ..")
else:
    print("You answered this Question correctly")
    