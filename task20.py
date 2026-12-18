'''
Task 20.
Write a program to input temperature and classify it:
• Above 30°C → Hot
• Between 15°C–30°C → Warm
• Below 15°C → Cold
'''

temperature = float(input("Enter temperature in Celsius: "))

if temperature > 30:
    print("It is hot")

elif temperature >= 15 and temperature <= 30:
    print("It is warm")

else:
    print("It is cold")