import tkinter as tk

def on_button_click(): 
    root.title("Button Clicked")
# Create the main window
root = tk.Tk()
root.title("Basic UI")

# Create a label
label = tk.Label(root, text="Press the button")
label.pack()

# Create a button
button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack()

# Start the main event loop
root.mainloop()
