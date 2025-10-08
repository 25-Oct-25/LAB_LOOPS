n=int(input("Enter a positive integer: "))

sum=0
while n<1:
    n=int(input("Is not correct please Enter a positive integer: "))
else:    
    for i in range(1,n+1,1):
    
        if i%2==0:
            sum+=i
    print(f"The sum of even numbers between 1 and {n} is {sum}.")
