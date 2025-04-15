import random


def get_random_code():
    possible_integers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    code = random.sample(possible_integers, 4)
    return code

def check_guess_accuracy(code, guess):
    reds = 0
    whites = 0

    for position in range(4):
        #user guessed the digit correctly for this spot in the code
        if str(code[position]) == guess[position]:
            reds += 1

        #user put this digit in the code at a different spot
        elif str(code[position]) in guess:
            whites += 1

    score = [reds, whites]
    return score

def check_guess_viability(guess, guesses):
    
        
    for score, code in guesses.items():             #check past occurances of the digits in current guess
       # numbers = code
        r_count = score.count('r')
        w_count = score.count('w')
        for digit in guess:

            if digit in code:
                if guess.index(digit) == code.index(digit):  #same number in same place
                    if r_count == 0:
                        return False
                    if r_count > 0:
                        r_count -= 1
                     #   numbers.remove(digit)
                        pass
                else:                                        #same number in different same place
                    if w_count > 0:
                        w_count -= 1
                        continue
                    if w_count == 0:
                        return False  
                    
        if r_count > 0 or w_count > 0:              #if there were reds or whites that were unnadressed in current guess
            return False
    

    return True

#see what role user wants to play
user_role = input("Which role do you want to play, code-maker ('cm') or code-breaker ('cb')?\n")


#if the user wants to be the code-breaker, the cpu is the code-maker
if user_role == 'cb':
    code = get_random_code()

    guesses_used = 0

    not_guessed = True
    while not_guessed:
        #getting user's guess (unless they're out of guesses)
        if guesses_used == 0:
            user_guess = input("what's your first guess? (submit guesses of my four digit code in a comma seperated list)\n").lower()
            user_guess = user_guess.split(', ')
        elif guesses_used < 8:
            guesses_left = 8 - guesses_used
            user_guess = (input("What's your next guess? Guesses left: " + str(guesses_left) + "\n")).lower()
            user_guess = user_guess.split(', ')
        elif guesses_used >= 8:
            print("You've used all of your 8 guesses. You lose.")
            print("The code was:", code)
            break

        score = check_guess_accuracy(code, user_guess)

        if score == [4, 0]:
            print("You guessed it! \nGood game!")
            not_guessed = False
        else:
            print("Your score:", score[0], "reds, and", score[1], "whites.\n")

        guesses_used += 1



#if the user wants to be the code-maker, the cpu is the code-breaker
if user_role == 'cm':
    guesses = {}
    not_guessed = True

    print("Respond to the CPU's guesses with its score - 'r' for red (right number, right spot) and 'w' for white (right number, wrong spot).")
    print("Enter score as a comma seperated list (e.g. r, r, w, w)")

    while not_guessed:
        guess = get_random_code()
        while check_guess_viability(guess, guesses) is False:
            guess = get_random_code()

        print(guess)
        score = input("").lower()

        guesses[score] = guess


        if score == 'rrrr' or score == 'r, r, r, r':
            print("I won!")
            not_guessed = False
        

    


