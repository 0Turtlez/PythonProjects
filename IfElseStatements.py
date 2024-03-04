# if statement = a block of code that will only execute if a condition is true

age = int(input("How old are you?: "))

if age >= 18:
    print("You are an adult!")
elif age < 0:
    print("How are you typing this!?!?")
else:
    print("You are a child!")
