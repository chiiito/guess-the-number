import random
random_num = random.randint(1, 100)

while True:
    try:
        guessed_num = int(input("Pick a number from 1-100: "))
    except ValueError:
        print("Invalid Input")
        continue
    if (guessed_num == random_num):
        print("You got it right!")
        break
    elif (guessed_num > random_num):
        print("Number is too high!")
    else:
        print("Number is too low!")
