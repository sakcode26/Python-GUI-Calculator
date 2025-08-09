import tkinter as tk

# Function to update the expression in the entry box
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Function to evaluate the expression
def equalpress():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = ""
    except:
        equation.set(" error ")
        expression = ""

# Function to clear the entry box
def clear():
    global expression
    expression = ""
    equation.set("")

# Main code
if __name__ == "__main__":
    gui = tk.Tk()
    gui.configure(background="lightgray")
    gui.title("Simple Calculator")
    gui.geometry("300x400")

    expression = ""
    equation = tk.StringVar()

    entry_field = tk.Entry(gui, textvariable=equation, font=('Arial', 18), bd=10, insertwidth=2, width=14, borderwidth=4)
    entry_field.grid(row=0, column=0, columnspan=4)

    buttons = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
        ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
    ]

    for (text, row, col) in buttons:
        if text == "=":
            action = equalpress
        else:
            action = lambda x=text: press(x)
        tk.Button(gui, text=text, padx=20, pady=20, font=('Arial', 14), command=action).grid(row=row, column=col)

    tk.Button(gui, text='Clear', padx=85, pady=20, font=('Arial', 14), command=clear).grid(row=5, column=0, columnspan=4)

    gui.mainloop()
