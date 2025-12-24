#CS 1026A Fal#CS 1026A Fall 2025
#Assignment X: Wordle Game
#Created by: Sahasra Chityala
#Student ID: schitya
#Student Number: 25152858
#File created: October 19th 2025

# This file is a Wordle like word game where users will have to guess a word in 6 attempts.
# After each guess the system will return either ^, *, or ! which will indicate if
# the letters they guessed are in the final word, if the spot matches the final word
# or if the letter isnt in the final word at all.

# import the get_rand_words function from randwords to use in this code
from randwords import get_rand_word

#this function outputs the length of the word the user will be guessing
# and also asks for the users first guess input
def guess_word(length):

    # ask the user for thier first guess
    guess = input("Guess a word of length " + str(length) + ": ")

    # if the user enters wrong legth return empty value
    if len(guess) != length:
        print ("incorrect length")
        return ""

    # if they enter the right length , then return the case sensitive value
    # of the guess word so its all upper case
    else:
        return guess.upper()


# this fucntions checks the guess word with the actual word and returns symbols
def check_guess(guess, actual):

    #change both words so they are case sensitive and always upper case
    guess = guess.upper()
    actual = actual.upper()

    #set the length value from the guess_word fucntion to be equal to the actual word
    length = len(actual)

    # double check to make sure guess is the same length as actual
    if len(guess) != length:
        return "^" * len(guess)

    # create output list that holds the sting values of the length of the index for the results
    # since the length is possible to change, we multiply by length to account for everything
    output = ["^"] * length

    # create a variable to mark letters that have already been checked
    # this is useful for leters that repeat in different indexes
    actual_letters = list(actual)

    # first check for exact matches within the index
    for i in range(length):
        if guess[i] == actual_letters[i]:
            output[i] = "!"
            actual_letters[i] = "/"

    # then check for letters in wrong position but the letter
    # are still within the actual word
    for i in range(length):
        if output[i] == "!":
            continue
        if guess[i] in actual_letters:
            output[i] = "*"
            actual_letters[actual_letters.index(guess[i])] = "/"

    # now combine and store our output in one string
    return "".join(output)


# this function controls the users actual inputs and tracks the amount
# of times they guess before the game comes to an end and outputs
# if they won or lost
# this fucntion also calls get_rand_word() from the randwords.py file to
# generate random words in varius lengths to set as the actual word
def play_game( actual = ""):

    # pick a random word fron the function in randwords.py if actual is empty
    if actual == "":
        actual = get_rand_word()

    # change the new words recived for actual to also be upper case
    actual = actual.upper()

    # now finally set length to the length of the actual value we
    # just got from the get_rand_word() fucntion
    length = len(actual)

    # set a variable to count and keep track of the guess attempts
    attempt = 0
    guess = ""

    # this keeps asking the user until they enter the right size
    # after 6 attempts the game ends and print if they won or list
    while attempt < 6:
        guess = guess_word(length)
        if guess == "":
            continue  # invalid guess, ask again

        # incrememnt the variable after each attempt
        attempt += 1
        result = check_guess(guess, actual)
        print(result)

        # show what guess atttempt it is after each input
        print("Guess #" + str(attempt))

        # if the guess word and actual word are the same output You Won
        if guess == actual:
            print("You won!")
            return

    # otherwise output You Lost if the user cant guess in under 6 attempts
    print("You lost!")













