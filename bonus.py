##نواف البريكان


flag =True
while flag:
    number = int(input("Enter a positive integer greater than 1: "))
    sum =0
    if number >0 and number !=1:
        for i in range (1,number+1):
            if i % 2 == 0:
                sum += i
        print("The sum of all even numbers between 1 and",number," is ",sum)
        flag = False
    elif number ==1:
        print("Please enter a number greater than 1.")
    elif number == 0:
        print("Zero is neither positive nor negative. Please enter a positive integer.")
    else:
        print("Invalid input! Please enter a positive integer.")