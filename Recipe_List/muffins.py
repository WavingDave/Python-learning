def muffin_recipe():
    
    portions = float(input("Please enter the number of servings: "))

    eggs = 4
    flour = 200
    milk = 50
    sugar = 150
    baking_powder = 1
    vanilla_sugar = 1
    oil = 150

    for x in [
                str(portions * eggs) + " eggs",
                str(portions * flour) + " g flour",
                str(portions * milk) + " ml milk",
                str(portions * sugar) + " g sugar",
                str(portions * baking_powder) + " pack(s) baking powder",
                str(portions * vanilla_sugar) + " pack(s) vanilla sugar",
                str(portions * oil) + " ml oil"
            ]:
        
        print(x)
