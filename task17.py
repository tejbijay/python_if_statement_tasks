


side_1 = float(input("Enter a side 1: "))
side_2 = float(input("Enter a side 2: "))
side_3 = float(input("Enter a side 3: "))

if side_1 + side_2 > side_3 and side_1 + side_3 > side_2 and side_2 + side_3 > side_1:
    print("The given values can form a valid triangle")

else:
    print("The given values cannot form a valid triangle")