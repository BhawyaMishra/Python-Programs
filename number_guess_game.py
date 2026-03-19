import random            

easy_level_turns=10
hard_level_turns=5

turn=0

def check(user_guess,actual_answer,turns):
    if user_guess<actual_answer:
        print("Too Low.")
        return turns-1
    elif user_guess>actual_answer:
        print("Too High.")
        return turns-1
    else:
        print(f"You got it! The answer is {actual_answer}!!")

def set_difficulty():
    level=input("Choose a difficulty. Type 'easy' or 'hard': ") 
    if level=="easy":
        return easy_level_turns
    else:
        return hard_level_turns
def game():
    print("Welcome to the number Guessing Game\n")
    print("I'm thinking of a number between 1 and 100.")
    answer=random.randint(1,100)
    print(f"pssst answer is {answer} shh")

    turns=set_difficulty()

    guess=0
    while guess!=answer:
        print(f"You have {turns} attempts remaining to guess the number")
        guess=int(input("Make a guess: ")) 
        turns=check(guess,answer,turns) 
        if turns==0:
            print("You're out of guesses. You lose :( ")
            return
        elif guess!=answer:
            print("Guess again.")

game() 