
postive_int=int(input("Enter a positive intger: "))

sum=0

for n in range(postive_int+1) :
    if n%2 == 0:
        sum+=n
    
print(f"The sum of number between 1 and {postive_int} is {sum}")

