# condition and conditon: both have to be true
# condition or conditon: one has to be true
# not(conditions): inverts

temperture = input("What is the temperature outside?: ")

if temperture >= 0 and temperture <= 30:
    print("It is nice out")
    print("Enjoy the fresh air")
elif temperture > 30 or temperture < 0:
    print("That some extreme temperature out")
    print("Probally should spend the day inside")
if not(temperture >= 0 and temperture <= 30):
    print("That some extreme temperature out")
    print("Probally should spend the day inside")
elif not(temperture > 30 or temperture < 0):
    print("It is nice out")
    print("Enjoy the fresh air")
