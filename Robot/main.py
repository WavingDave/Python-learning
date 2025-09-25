from recharge import recharge

akku = 100

while akku > 10:

    if akku > 10:
        print("I'm working")
        akku -= 10
    if akku < 50:
        print("I'm working", + akku)
        akku -= 10
    if akku <= 10:
        print("Battery charging")
        akku = recharge(akku)
    
        
