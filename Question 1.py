from tkinter import *

# Create window
root = Tk()
root.title("MATHEMATICAL CALCULATOR (MC)")
root.geometry("350x450")

# Entry field
entry = Entry(root, width=25, font=("Arial", 20), borderwidth=5, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Button click function
def click(num):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, str(current) + str(num))

# Clear screen
def clear():
    entry.delete(0, END)

# Calculate result
def equal():
    try:
        expression = entry.get().replace("^", "**")
        result = eval(expression)
        entry.delete(0, END)
        entry.insert(0, result)
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

# Turn off calculator
def off():
    root.destroy()

# Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('%', 4, 2), ('+', 4, 3),
    ('^', 5, 0), ('=', 5, 1), ('C', 5, 2), ('OFF', 5, 3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, width=8, height=3,
               command=equal).grid(row=row, column=col)
    elif text == "C":
        Button(root, text=text, width=8, height=3,
               command=clear).grid(row=row, column=col)
    elif text == "OFF":
        Button(root, text=text, width=8, height=3,
               command=off).grid(row=row, column=col)
    else:
        Button(root, text=text, width=8, height=3,
               command=lambda t=text: click(t)).grid(row=row, column=col)

root.mainloop()