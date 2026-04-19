import tkinter as tk
from tkinter import messagebox

contacts = []

def add_contact():
    contact = {
        "name": name_entry.get(),
        "phone": phone_entry.get(),
        "email": email_entry.get(),
        "address": address_entry.get()
    }

    if contact["name"] == "" or contact["phone"] == "":
        messagebox.showwarning("Warning", "Name and Phone required!")
        return

    contacts.append(contact)
    update_list()
    clear_fields()

def update_list():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def search_contact():
    keyword = search_entry.get().lower()
    listbox.delete(0, tk.END)

    for c in contacts:
        if keyword in c["name"].lower() or keyword in c["phone"]:
            listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def delete_contact():
    try:
        selected = listbox.curselection()[0]
        contacts.pop(selected)
        update_list()
    except:
        messagebox.showwarning("Warning", "Select a contact!")

def update_contact():
    try:
        selected = listbox.curselection()[0]
        contacts[selected] = {
            "name": name_entry.get(),
            "phone": phone_entry.get(),
            "email": email_entry.get(),
            "address": address_entry.get()
        }
        update_list()
    except:
        messagebox.showwarning("Warning", "Select a contact!")

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Contact Manager")
root.geometry("450x500")

tk.Label(root, text="Contact Manager", font=("Arial", 16, "bold")).pack(pady=10)

# Inputs
name_entry = tk.Entry(root)
name_entry.pack(pady=5)
name_entry.insert(0, "Name")

phone_entry = tk.Entry(root)
phone_entry.pack(pady=5)
phone_entry.insert(0, "Phone")

email_entry = tk.Entry(root)
email_entry.pack(pady=5)
email_entry.insert(0, "Email")

address_entry = tk.Entry(root)
address_entry.pack(pady=5)
address_entry.insert(0, "Address")

# Buttons
tk.Button(root, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(root, text="Update Contact", command=update_contact).pack(pady=5)
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

# Search
search_entry = tk.Entry(root)
search_entry.pack(pady=5)
search_entry.insert(0, "Search")

tk.Button(root, text="Search", command=search_contact).pack(pady=5)

# List
listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)

root.mainloop()