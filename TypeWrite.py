import time
import os
import sys
# Clear console output
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# Creates type writer effect to text phrases
def typewrite(maxRowLength, indent, lineStr):
    rowCharCount = 0

    for char in lineStr:
        if(char == " "):
            print(char, end="")
            time.sleep(.01)
        # Checks if the row cap is met, and if it has, if next character to print is a " " then it will indent
        if (rowCharCount >= maxRowLength and char == " "):
            rowCharCount = 0
            print()
            print(" " * indent, end="")
        elif(char != " "):
            print(char, end="")
            time.sleep(.025)
        rowCharCount += 1
    print()

def printIndent(indentSize):
    print(" " * indentSize, end="")

phrase = "In publishing and graphic design, Lorem ipsum is a placeholder text commonly used to demonstrate the visual form of a document or a typeface without relying on meaningful content. Lorem ipsum may be used as a placeholder before the final copy is available. It is also used to temporarily replace text in a process called greeking, which allows designers to consider the form of a webpage or publication, without the meaning of the text influencing the design."
maxRowLen = 80
indentSize = 25
clear_console()
printIndent(indentSize)
typewrite(maxRowLen, indentSize, phrase)

print()
input("Press enter to end: ")

clear_console()