import tkinter as tk
from tkinter import messagebox

notes = {}

def add_note():
    title = entry_title.get()
    body = text_body.get("1.0", tk.END).strip()

    if title == "" or body == "":
        messagebox.showwarning("Warning", "Title and Body cannot be empty")
        return

    notes[title] = body
    messagebox.showinfo("Success", "Note added/updated successfully")
    clear_fields()
    update_listbox()

def view_note():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a note to view")
        return

    title = listbox.get(selected)
    text_body.delete("1.0", tk.END)
    text_body.insert(tk.END, notes[title])

def delete_note():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a note to delete")
        return

    title = listbox.get(selected)
    del notes[title]
    messagebox.showinfo("Deleted", "Note deleted successfully")
    clear_fields()
    update_listbox()

def update_listbox():
    listbox.delete(0, tk.END)
    for title in notes:
        listbox.insert(tk.END, title)

def clear_fields():
    entry_title.delete(0, tk.END)
    text_body.delete("1.0", tk.END)

# GUI setup
root = tk.Tk()
root.title("Notes App")

# Title
tk.Label(root, text="Title").pack()
entry_title = tk.Entry(root, width=40)
entry_title.pack()

# Body
tk.Label(root, text="Body").pack()
text_body = tk.Text(root, height=10, width=40)
text_body.pack()

# Buttons
tk.Button(root, text="Add / Edit", command=add_note).pack(pady=5)
tk.Button(root, text="View", command=view_note).pack(pady=5)
tk.Button(root, text="Delete", command=delete_note).pack(pady=5)

# Listbox
tk.Label(root, text="Your Notes").pack()
listbox = tk.Listbox(root, width=40)
listbox.pack()

root.mainloop()