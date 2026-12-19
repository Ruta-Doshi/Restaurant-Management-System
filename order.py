import os
import sqlite3
import tkinter as tk
from tkinter import messagebox
import theme

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant.db")

conn = sqlite3.connect(DB)

# add a total column the first time (older orders will have none)
columns = [row[1] for row in conn.execute("PRAGMA table_info(orders)")]
if "total" not in columns:
    conn.execute("ALTER TABLE orders ADD COLUMN total INTEGER")
    conn.commit()

menu = conn.execute("SELECT item_name, price FROM menu").fetchall()

root = theme.window("Order Panel", "440x600")

# buttons stay at the bottom; the menu scrolls above them
bar = tk.Frame(root, bg=theme.BG, pady=12)
bar.pack(side="bottom", fill="x")

canvas = tk.Canvas(root, bg=theme.BG, highlightthickness=0)
scroll = tk.Scrollbar(root, command=canvas.yview)
canvas.configure(yscrollcommand=scroll.set)
scroll.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

rows = tk.Frame(canvas, bg=theme.BG)
frame_id = canvas.create_window(0, 0, window=rows, anchor="nw")
rows.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.bind("<Configure>", lambda e: canvas.itemconfig(frame_id, width=e.width))
root.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(-1 if e.delta > 0 else 1, "units"))

boxes = []
for name, price in menu:
    row = tk.Frame(rows, bg=theme.CARD, padx=14, pady=8)
    row.pack(fill="x", padx=14, pady=4)
    tk.Label(row, text=name, bg=theme.CARD, fg=theme.TEXT, font=theme.BOLD).pack(side="left")
    box = tk.Spinbox(row, from_=0, to=20, width=4, font=theme.FONT, justify="center")
    box.pack(side="right")
    tk.Label(row, text=f"Rs. {price}", bg=theme.CARD, fg=theme.GREEN,
             font=theme.FONT).pack(side="right", padx=16)
    boxes.append((name, price, box))

def submit_order():
    lines, total = [], 0
    for name, price, box in boxes:
        qty = box.get().strip()
        if not qty.isdecimal():
            messagebox.showerror("Error", f"Enter a valid quantity for {name}.")
            return
        qty = int(qty)
        if qty > 0:
            lines.append(f"{name} x {qty} = Rs. {price * qty}")
            total += price * qty

    if not lines:
        messagebox.showwarning("Order", "No items selected.")
        return

    conn.execute("INSERT INTO orders(items, total) VALUES (?, ?)", (", ".join(lines), total))
    conn.commit()
    messagebox.showinfo("Bill", "\n".join(lines) + f"\n\nTotal: Rs. {total}")

    for _, _, box in boxes:
        box.delete(0, tk.END)
        box.insert(0, "0")

def view_history():
    rows = conn.execute("SELECT id, items, total FROM orders ORDER BY id DESC LIMIT 10").fetchall()
    text = "\n\n".join(
        f"Order {oid}: {items}" + (f"\nTotal: Rs. {total}" if total is not None else "")
        for oid, items, total in rows
    )
    messagebox.showinfo("Last 10 Orders", text or "No orders yet.")

theme.button(bar, "Generate bill", submit_order).pack(side="left", expand=True)
theme.button(bar, "Order history", view_history).pack(side="left", expand=True)

root.mainloop()
conn.close()