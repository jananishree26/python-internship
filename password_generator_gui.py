import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showwarning("Warning", "Enter a valid length!")
            return
    except:
        messagebox.showerror("Error", "Please enter a number!")
        return

    characters = string.ascii_lowercase

    if var_upper.get():
        characters += string.ascii_uppercase
    if var_digits.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showwarning("Warning", "Select at least one option!")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    result_var.set(password)

def copy_password():
    password = result_var.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

# Main Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x350")
root.resizable(False, False)

# Title
tk.Label(root, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Length input
tk.Label(root, text="Enter Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.pack(pady=5)

# Options
var_upper = tk.BooleanVar()
var_digits = tk.BooleanVar()
var_symbols = tk.BooleanVar()

tk.Checkbutton(root, text="Include Uppercase Letters", variable=var_upper).pack()
tk.Checkbutton(root, text="Include Numbers", variable=var_digits).pack()
tk.Checkbutton(root, text="Include Symbols", variable=var_symbols).pack()

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

# Result
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, width=30, font=("Arial", 12), justify="center").pack(pady=5)

# Copy Button
tk.Button(root, text="Copy to Clipboard", command=copy_password).pack(pady=10)

root.mainloop()