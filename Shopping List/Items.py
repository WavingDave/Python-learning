
def addItem (count):
    itemlist = []
    for c in range(count):
        item = input(f"Please enter the item Nr. {c + 1}: ")
        itemlist.append(item)
    return itemlist