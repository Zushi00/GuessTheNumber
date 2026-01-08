import random

target = random.randint (1, 20)
count = 0

print("I'm thinking of a number between 1 and 20, try to guess it. ")

guess = int(input("What's your first guess? "))

def checkNumber (g):
    if g > target:
        print("Too high! Try again. ")
        print (target)
    elif g < target:
        print("Too low! Try again. ")
    elif ValueError:
        print("Please enter a valid number. ")

while guess != target:
    checkNumber (guess)
    count = count + 1
else:
    print ("You did it in " + count + "tries! ")
