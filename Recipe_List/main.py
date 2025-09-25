from pancake import pancake_recipe
from cheesecake import cheesecake_recipe
from apple_cake import apple_cake_recipe
from muffins import muffin_recipe

print(" 1. Pancakes\n 2. Cheesecake\n 3. Muffins\n 4. Apple Cake\n")
choice = int(input("Please select a recipe number: (1-4) "))

if choice == 1:
    pancake_recipe()
elif choice == 2:
    cheesecake_recipe()
elif choice == 3:
    muffin_recipe()
elif choice == 4:
    apple_cake_recipe()
else:
    print("Please enter a valid number")