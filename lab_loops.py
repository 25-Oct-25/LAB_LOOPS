## 1)
for num in range(45, 210):
    if num == 100:
        continue
    if num == 205:
        break
    print(num)

## 2)
quiz = "what is the product of 7 * 24 ? "

while input(quiz) != "168":
    print("Your Answer is wrong try again..")
else:
    print("You answered this Question correctly")


## bonus)
n = int(input("Enter a positive integer: "))
total = 0
for number in range(1, n + 1):
    if number % 2 == 0:
        total += number

print(f"The sum of even numbers between 1 and {n} is {total}.")