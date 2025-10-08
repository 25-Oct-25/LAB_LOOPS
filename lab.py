# The first requirement:

Numbers = range(45, 210)

for N in Numbers:
    if N == 100:   # to Skip the number 100
        continue
   
    if N > 205:    # to break the loop at 205
        break
    print(N)


# The second requirement:

anser = "what is the product of 7 * 24 ?"
print("-"*33)

# I used input() in loop to repeat question & use int() because the input is strning always
while int(input(anser)) != 168: 
    print ("Your Answer is wrong try again..")
else:
    print ("You answered this Question correctly")
