from user_rock_choice import user_choice
import random 
def rock_paper_scissor():
    c = random.choice(["rock","paper","scissor"])
    user = user_choice()
    if user == c:
        return "It's a Tie 🤐 "
        
    elif (user == "rock" and c == "scissor") or \
         (user == "paper" and c == "rock") or \
         (user == "scissor" and c == "paper"):
         return "You win! 🥳✅"
    else:
        return "You Loose 😓❌"
    