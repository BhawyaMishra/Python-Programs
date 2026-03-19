import random
print("Welcome to the rock,paper,scissors tournament!\n")

rock= """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper= """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors= """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game=[rock, paper, scissors]

choice=int(input("""What do you choose?\n
      0 for Rock
      1 for Paper
      2 for Scissors \n"""))
if choice>=0 and choice<=2:
    print("\n You chose: ")
    print(game[choice])

comp_choice=random.randint(0,2)
print("\n \n Computer chose: ")
print(game[comp_choice])

if choice>=3 or choice<0:
    print("invalid response")
elif choice==0 and comp_choice==2:
    print("You win!")
elif choice==2 and comp_choice==0:
    print("You lose!")
elif comp_choice>choice:
    print("You lose!")
elif choice>comp_choice:
    print("You win!")
elif choice==comp_choice:
    print("It's a draw!")
