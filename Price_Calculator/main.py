go_again = 'y'

while go_again != 'n':
    while True:
        try:
            words = int(input("Please enter the number of words: "))
            if words < 0:
                print("Please enter a valid number of words.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")
            
    tax = 1.19
    if words > 20000:
        price = 0.08
    elif words > 10000:
        price = 0.09
    elif words > 5000:
        price = 0.10
    elif words > 1000:
        price = 0.10
    elif words <= 500:
        price = 0.05

    price_without_tax = words * price
    price_with_tax = price_without_tax * tax

    print(f"The price for your translation is: {price_without_tax:,.2f} € without tax".replace('.', ','))
    print(f"And {price_with_tax:,.2f} € with 19% tax".replace('.', ','))

    while True:
        try:
            go_again = input("Do you want to calculate another price? (y/n): ").lower()
            if go_again not in ['y', 'n']:
                print("Please enter 'y' or 'n'.")
            else:
                break
        except ValueError:
            print("Please enter 'y' or 'n'.")

print("Thank you for using my price calculator. Goodbye!")