def apple_cake_recipe():

    portions = float(input("Please enter the number of servings: "))

    eggs = 3
    flour = 250
    butter = 125
    sugar = 125
    baking_powder = 0.5
    apples = 1.5

    for x in [
                str(portions * eggs) + " eggs",
                str(portions * flour) + " g flour",
                str(portions * butter) + " g butter",
                str(portions * sugar) + " g sugar",
                str(portions * baking_powder) + " g baking powder",
                str(portions * apples) + " kg apples"
            ]: 

        print(x)