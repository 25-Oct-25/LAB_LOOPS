while True :
    n:int = int(input("Enter a positive integer: "))
    if n >= 0 :
        break
    
total:int = 0

for i in range(1, n + 1) :
    if i % 2 == 0 :
        total += i

print(f"The sum of even numbers between 1 and {n} is {total}")


