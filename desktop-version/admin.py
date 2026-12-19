import os
import sqlite3
import tkinter as tk
from tkinter import messagebox
import theme

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant.db")

def add_item():
    name = name_entry.get().strip()
    price = price_entry.get().strip()
    if not name or not price.isdecimal() or int(price) <= 0:
        messagebox.showerror("Error", "Enter a name and a whole-number price above 0.")
        return
    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO menu(item_name, price) VALUES (?, ?)", (name, int(price)))
    conn.commit()
    conn.close()
    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    messagebox.showinfo("Success", "Item added.")

root = theme.window("Admin Panel", "400x340")
card = tk.Frame(root, bg=theme.CARD, padx=30, pady=20)
card.pack(padx=20, pady=25, fill="x")

def field(text):
    tk.Label(card, text=text, bg=theme.CARD, fg=theme.TEXT, font=theme.BOLD).pack(anchor="w")
    entry = tk.Entry(card, font=theme.FONT, bg=theme.BG, relief="flat")
    entry.pack(fill="x", ipady=5, pady=(4, 12))
    return entry

name_entry = field("Item name")
price_entry = field("Price (Rs.)")
theme.button(card, "Add item", add_item).pack(fill="x")
root.mainloop()