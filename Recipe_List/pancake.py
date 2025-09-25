def pancake_recipe():

    portions = float(input("Please enter the number of servings: "))

    eggs = 0.75
    flour = 100
    milk = 187.5

    for x in [
                str(portions * eggs) + " eggs",
                str(portions * flour) + " g flour",
                str(portions * milk) + " ml milk"
            ]:
        
        print(x)