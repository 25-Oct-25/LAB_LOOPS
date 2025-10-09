while True:
    s = input("Enter a positive integer n: ")
  
    if s != "" and not any((ch < '0' or ch > '9') for ch in s):
        n = int(s)
        if n >= 1:
            break
    print("n must be a positive integer (>= 1).")


even_sum = 0
for i in range(2, n + 1, 2):
    even_sum += i

print(f"The sum of even numbers between 1 and {n} is {even_sum}.")