from rockpaperscissor import rock_paper_scissor 
from diceroll import dice_roll

def play_game():
    print("WELCOME TO THE GAME MODE 👾")
    while True:
        print("\nEnter 1 to play ROCK 🪨 PAPER 📜 SCISSOR ✂️")
        print("Enter 2 to roll Dice Roll 🎲")
        print("Enter 3 to Exit 🚪")
        c = input()
        if c == "1":
            while True:
                print(rock_paper_scissor())         
                ag = input("want to play again yes/no :").lower()
                if ag != "yes":
                    print("Rock Paper Scissor Exited Successfully ‼️ ‼️")
                    break 
                
        elif c == "2":
            while True:
                print(dice_roll())         
                dc = input("Roll a dice 🎲 again yes/no :").lower()
                if dc != "yes":
                    print("Rolling Dice 🎲 Exited ‼️ ‼️ \n")
                    break 
                
        elif c =="3":
            print("Game Mode Exited SuccessfullY ‼️ ‼️")
            break
        else:
            print("Invalid Entry ❌")
            print("Enter Correct opotion")
            
play_game()