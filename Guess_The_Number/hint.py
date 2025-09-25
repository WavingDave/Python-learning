import random

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) +1):
        if n % i == 0:
            return False
    return True

class HintManager:

    def __init__(self, number):
        self.number = number
        self.all_hints = []
        if is_prime(number):
            self.all_hints.append("Your number is a prime number")
        if number % 2 == 0:
            self.all_hints.append("Your number is dividable by 2")
        if number >= 50:
            self.all_hints.append("Your number is greater or equal 50")
        if number <= 50:
            self.all_hints.append("Your number is less or equal 50")
        if number % 2 != 0:
            self.all_hints.append("Your number is uneven")
        if number % 2 != 0:
            self.all_hints.append("Your number is uneven")
        self.remaining_hints = self.all_hints.copy()

    def get_hint(self):
        if self.remaining_hints:
            hint = random.choice(self.remaining_hints)
            self.remaining_hints.remove(hint)
            return hint
        else:
            return "No more hints available"