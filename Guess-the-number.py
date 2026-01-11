import random

target = random.randint (1, 20)
count = 0

print("I'm thinking of a number between 1 and 20, try to guess it. ")

guess = int(input("What's your first guess? "))

def checkNumber (g):
    global count
    count += 1
    if g > target:
        result = ("Too high! Try again. ")
    elif g < target:
        result = ("Too low! Try again. ")
    elif g == target:
        result = (f"You did it in {count} tries")
    elif ValueError:
        result = ("Please enter a valid number. ")
    return (result)
    
checkNumber (guess)
print (result)

# import random

# print("I'm thinking of a number between 1 and 20, try to guess it. ")

# guess = int(input("What's your first guess? "))

# def checkNumber (guess, answer)
#     target = random.randint (1, 20)
#     count = 0
#     while guess != answer:
#         Try: