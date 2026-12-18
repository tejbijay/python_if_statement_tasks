shopping_bill = float(input("Please enter your shopping bill amount: "))


if shopping_bill > 1000:
    discounted_price = shopping_bill * 0.10
    final_amount = shopping_bill - discounted_price
    print(f"Your original bill was {shopping_bill}, so after 10% discount, "
          f"your net shopping bill is {final_amount}")
else:
    print(f"Your net shopping bill is {shopping_bill}")