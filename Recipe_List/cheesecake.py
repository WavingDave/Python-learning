def cheesecake_recipe():

    portions = float(input("Please enter the number of servings: "))

    eggs = 1
    flour = 200
    butter = 75
    sugar = 75
    baking_powder = 0.5
    curd = 500

    for x in [
                str(portions * eggs) + " eggs",
                str(portions * flour) + " g flour",
                str(portions * butter) + " g butter",
                str(portions * sugar) + " g sugar",
                str(portions * baking_powder) + " packs baking powder",
                str(portions * curd) + " g curd "
            ]:
        
        print(x)
