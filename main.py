import os
import subprocess
import sys
import tkinter as tk
import theme

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def open_panel(filename):
    subprocess.Popen([sys.executable, os.path.join(BASE_DIR, filename)], cwd=BASE_DIR)

root = theme.window("Restaurant Management System", "480x300")
tk.Label(root, text="What would you like to do?", bg=theme.BG, fg=theme.TEXT,
         font=theme.FONT).pack(pady=(30, 15))
theme.button(root, "Take an order", lambda: open_panel("order.py")).pack(fill="x", padx=100, pady=6)
theme.button(root, "Add menu items", lambda: open_panel("admin.py")).pack(fill="x", padx=100, pady=6)
root.mainloop()