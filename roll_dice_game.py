
import random
print("Welcome To The DIce Roll Game !")
total_score=0
while True:
    choice = input("Roll The Dice! (Yes/no)")
    if choice == "yes":
        dice =random.randint(1,6)
        print("You Rolled THE Dice",dice)
        if dice ==1:
            print("ohh you got 1 ! you lost all score")
            total_score =0
        else:
            total_score+=dice
        
    elif choice == "no":
        print("Game Over")
        print("Your Total Score IS :",total_score)
    else:
        print("Invalid Syntax")
