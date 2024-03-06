# Loop Control Statements = change a loops execution from it normal sequence

# break     =   used to terminate the loop
# continue  =   skips to the next iteration of the loop
# pass      =   does nothing, acts as placeholder

# while True:
#     name = input("Enter Your Name: ")
#     if name != "":
#         break

# phoneNumber = "123-456-7890"

# for i in phoneNumber:
#     if i == "-":
#         continue
#     print(i, end="")

for i in range(1,21):
    if i == 13:
        pass
    else:
        print(f"{i} ", end="")