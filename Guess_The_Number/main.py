import random
from hint import HintManager


solution = random.randint(1, 100)
guess = None
trys = 0

hint_manager = HintManager(solution)

print(solution)

while guess != solution:

    guess = int(input("Please guess the number: "))
    trys += 1

    if guess == solution:
        print("Correct! You guessed the number in ", trys, " trys")
    elif abs(guess - solution) <= 10:
        print("You are very close!\n Here is your hint: ", hint_manager.get_hint())
    elif abs(guess - solution) <= 30:
        print("Almost there.\n Here is your hint: ", hint_manager.get_hint())
    else:
        print("Far away! \n Here is your hint: ", hint_manager.get_hint())