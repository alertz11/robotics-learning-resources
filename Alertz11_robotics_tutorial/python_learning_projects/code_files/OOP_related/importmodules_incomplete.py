#what is a module? a module is a piece of code that has been taken from other file which is displayed within this python file, some common examples of this are the import random
# below is an example of a little guessing game created using the random import, some other example of how this could be used is in a dice rolling game or something that needs a random number 



import random
while True:

    number_random = random.randint(1,3)

    guessable_number:int = input("what do you guess? ")

    if int(guessable_number) == number_random:
        print("you where correct!")
        print(f'The random number is {number_random}! ')
        break
    else:
        print("You where wrong!")




    print(f'The random number is {number_random}! ')