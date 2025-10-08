while True :
   answer = input("what is the product of 7 * 24 ?") 
    
   if answer.isdigit() and int (answer) == 168:
      print("You answered this question correctly")
      break
   else :
      print("Your answer is wrong, try again ..")