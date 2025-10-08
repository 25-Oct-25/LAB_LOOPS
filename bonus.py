userInput = input("Input positive integer number : ")
inputNumbers = int(userInput)


sum = 0
for i in range (1,inputNumbers+1):
    if i % 2 == 0:
        sum+= i
        print(i)

print(f"The sum of even numbers between 1 and {inputNumbers} is {sum}")

