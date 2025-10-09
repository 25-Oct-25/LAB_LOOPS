TARGET = 7 * 24  # 168

while True:
    reply = input("What is the product of 7 * 24? ")

    # نسمح فقط بأرقام خالصة (أي مسافات/رموز ستفشل تلقائيًا)
    if reply.isdigit():
        if int(reply) == TARGET:
            print("You answered this Question correctly")
            break
        else:
            print("Your Answer is wrong, try again..")
    else:
        print("Please enter a number.")