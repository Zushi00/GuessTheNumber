import random

target = random.randint (1, 20)
count = 0

def play_game():
    global count
    global target

    print("I'm thinking of a number 1 - 20, try to guess it! ")
    def check_guess():
        global count
        count += 1
        userNum = int(input("Enter a number. "))
        if userNum not in range (1, 21):
            print ("Please enter a valid number. ")
            return check_guess()
        elif userNum > target:
            print ("Your guess was too high. Try again. ")
            return check_guess()
        elif userNum < target:
            print ("Your guess was too low. Try again. ")
            return check_guess()
        elif userNum == target:
            if count == 1:
                return (f"Impressive! It only took you 1 try! ")
            else:
                return (f"You guessed the number in {count} tries! ")
    result = check_guess()
    print (result)
        
play_game()
