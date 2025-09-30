import random
print("Guess the number between 1-50")

guess=random.randint(1,50)

while True:

    firstguess=(int(input("Guess the number:   ")))
    if firstguess<guess:
        print("your number is too small")
    elif firstguess>guess:
        print("YOUR NUMBER IS tOO BIG")
    else:
        print("YOU ARE CORRECT!!!!!!!!!!!!")
        break

