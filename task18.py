electric_bill = float(input("Enter electric bill: "))

if electric_bill <= 100:
    net_amount = electric_bill * 5

    print(f"Your electric bill is {electric_bill}. So, with Rs 5 per unit, your"
          f" Net amount is {net_amount}")

elif electric_bill >= 101 and electric_bill <= 200:
    net_amount = electric_bill * 7

    print(f"Your electric bill is {electric_bill}. So, with Rs 7 per unit, your"
          f" Net amount is {net_amount}")

else:
    net_amount = electric_bill * 10
    print(f"Your electric bill is {electric_bill}. So,with Rs 10 per unit your"
          f" Net amount is {net_amount}")