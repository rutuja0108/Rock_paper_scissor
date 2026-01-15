""""
work flow of project
Input from user (rock, paper, scissor)=
Computer choice(Rock,paper ,scissor)=
Result print

cases
1-Rock
rock-rock=tie
rock-paper=paper win
rock-scissor=rock win

2-Paper
paper-paper=tie
paer-rock=paper win
paper-scissor=scissor win

3-Scissor
scissor-scissor=tei
scissor-paper=scissor win
scissor-rock=rock win

"""
import random

item_list=["Rock","Paper","Scissor"]

user_choice=input("Enter User Move : ( Rock , Paper , Scissor) = ")
comp_choice=random.choice(item_list)

print(f"User Choice ={user_choice}, Computer Choice ={comp_choice}")

if user_choice==comp_choice:
    print("Both choose Same move = Match Tie")

elif user_choice=="Rock":
    if comp_choice=="Paper":
        print("Paper Covers Rock , Computer Win")
    else:
        print("Rock Smashesh Scissor , You Win")

elif user_choice=="Paper":
    if comp_choice=="Scissor":
        print("Scissor Cuts Paper , Computer Win")
    else:
         print("Paper Covers Rock , You Win")
        

elif user_choice=="Scissor":
    if comp_choice=="Paper":
        print("Scissor cuts Paper , You Win")
    else:
        print("Rock Smashesh Scissoer , Computer Win")
