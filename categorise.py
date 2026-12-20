def categorise(score):
    if score >= 70:
        return "hot"
    elif score >= 40:
        return "warm"
    else:
        return "cold"
print(categorise(70))
print(categorise(69))
print(categorise(40))
print(categorise(39))
print(categorise(0))
print(categorise(69.5))
