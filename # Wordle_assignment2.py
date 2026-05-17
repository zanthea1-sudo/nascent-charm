# interactive wordle game to guess a hidden 5-letter word; with 6 attempts to guess the word
# choose a random word from a list of valid words 
# for each letter in the guess, return G (green) for correct letter and position,  Y (yellow) for correct letter and incorrect position, and R (red) for neither correct letter or position exit when gues is correct or when attempts are exhausted

# Contants: WORDLENGTH = 5 MAXGUESSES = 6 
# target_words = []
# GuessHistory = []
# FeedbackHistory = []
# word_to_guess is randomly selected and hidden from the user
# num_guesses a counter initialized to 0, +=1 for each guess
# guess is current guess
# feedback is the color symbols for each letter in the word 
# GuessHistory and FeedbackHistory initilized as empty lists 
# validate guess and word length 
# option to QUIT 
# guess matches word_to_guess 
# functions: choose_word() to select a random word from the list of target words
    # is_valid_guess(guess) checks match
    # evaluate_guess(word_to_guess, guess) compares and generates feedback 
    # print_feedback(guess, feedback) 
    # is_correct_guess(FeedbackHistory) checks FeedbackHistory if all letters are green
    # game_over(num_guesses)
    
import random    #import module name 

WORDLENGTH = 5
MAXGUESSES = 6 
FeedbackHistory = []
GuessHistory = []
num_guesses = 0
target_words = ["misty", "rainy", "sunny", "cloud", "storm", "windy", "foggy", "clear", "breezy", "humid", "snowy"]
# target words describe weather 
word_to_guess = random.choice(target_words)
def is_valid_guess(guess) :
    if len(guess) != WORDLENGTH:
        return False
    else:
        return True
    
def evaluate_guess(word_to_guess:str, guess:str) :  
    feedback = ""
    for i, char in enumerate(guess): #
        if  char == word_to_guess[i]:
            print(f"index {i}: '{char}' is in the correct position (Green)")
            feedback += "G(🟩)"
        elif char in word_to_guess:
            print(f"index {i}: '{char}' is in the word but in the wrong position (Yellow)")
            feedback += "Y(🟨)"
        else:
            print(f"index {i}: '{char}' is not in the word (Red)")
            feedback += "R(🟥)"
    return feedback

def is_correct_guess(FeedbackHistory):
    if FeedbackHistory == "G(🟩)G(🟩)G(🟩)G(🟩)G(🟩)":
        return True
    else: 
        return False
        

while num_guesses <= MAXGUESSES:
    guess = input(f"Guess a {WORDLENGTH}-letter word related to weather: ").lower() # added hint that word is related to weather
    num_guesses += 1 
    print(num_guesses) 
    if num_guesses > MAXGUESSES:
        print(f"Game over. You've used all {MAXGUESSES} attempts. The word was '{word_to_guess}'.")
        break
    if guess == "quit":
        print("Game over. Thanks for playing!")
        break

    if not is_valid_guess(guess):
        print("Invalid guess: guess must be a 5-letter word. Try again.")
        continue
        
    feedback = evaluate_guess(word_to_guess, guess)
    FeedbackHistory = feedback      #pass the baton
    print([FeedbackHistory])
    if is_correct_guess(FeedbackHistory) == True:
        print("Congratulations! You've guessed the word!")
        break
    elif is_correct_guess(FeedbackHistory) == False:
        print("Not all letters match; try again!")
    elif num_guesses == MAXGUESSES:
        print(f"Game over. You've used all {MAXGUESSES} attempts. The word was '{word_to_guess}'.")
        break 
     





