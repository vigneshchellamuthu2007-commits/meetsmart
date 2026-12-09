
import random

num = random.randint(1, 50)

guess = int(input("guess a number :(1-50)"))

if guess == num:
    print("correct you win")
else:
    print("wrong")
    print("secrete number is:", num)
