num:str= input("Please enter a number: ")
num_int:int= int(num)
result:int=0


if num_int>0:
    for i in range(0,num_int+1,2):
        result+=i
    print(f"The result is: {result}")