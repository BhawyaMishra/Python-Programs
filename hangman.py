import random

print("Welcome to the Hangman Game\n")

stages=['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''    
'''] 

word_list=["camel", "aardvark", "baboon"]

lives=6

word= random.choice(word_list)

placeholder=""

word_length=len(word)
for position in range(word_length):
    placeholder +="_"
    
print("Word to guess: "+placeholder)    

game_over=False
correct_letters=[]

while not game_over:
    guess=input("Guess a letter: ").lower()
    
    if guess in correct_letters:
        print(f"You have already guessed {guess}\n")
        
    display=""

    for letter in word:
        if letter==guess:
            display+=letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display+=letter
        else:
            display+="_"

    print(display)        

    if guess not in word:
        lives-=1
        if lives==0:
            games_over=True
            print("You lose.")

    if "_" not in display:
        game_over=True
        print("You Win!")     
    
    print(stages[lives]) 