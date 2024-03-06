import tkinter as tk

def on_9button_click(): 
    root.title("Button Clicked")

root = tk.Tk()
root.geometry("250x300")
root.title("Basic UI")

canvas = tk.Canvas(root, width=250, height=300)
canvas.pack()

# Create a label
label = tk.Label(root, text="Press the button")
label.pack()

# Button Hieght and Width
heightVal = 10
widthVal = 10
# Create a button
button = tk.Button(root, text= "9\n\n9", command=on_9button_click, width=widthVal)
button.pack()


# Start the main event loop
root.mainloop()
