try:
    bill = float(input("Bill amount: "))
    tip_percent = float(input("Tip percent: "))
except ValueError:
    print("Please enter numbers only.")
    exit()

tip = bill * tip_percent / 100
total = bill + tip

print("Tip:", tip)
print("Total:", total)
