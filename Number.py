# number guessing game 

import random

print("Number Guessing Game")

num = random.randint(1,100)

while True :
    try:
        guessnumber = input("Guess the number between 1 and 100 : ")
        guess = int(guessnumber)
    
        if guess < num  :
            print("Too low :(")
        elif guess > num:
            print("Too High :(")      
        else :         
            print("congratulation! you guessed the number :)")
            break

    except ValueError:
        print("Please Enter a valid number")