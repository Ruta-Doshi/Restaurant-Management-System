import tkinter as tk

BG = "#EEF4EC"      # light sage background
CARD = "#FFFFFF"
GREEN = "#1F5C46"   # headers
ACCENT = "#F2A93B"  # turmeric buttons
TEXT = "#233028"
FONT = ("Segoe UI", 11)
BOLD = ("Segoe UI", 11, "bold")

def window(title, size):
    root = tk.Tk()
    root.title(title)
    root.geometry(size)
    root.configure(bg=BG)
    tk.Label(root, text=title, bg=GREEN, fg="white",
             font=("Georgia", 17, "bold"), pady=16).pack(fill="x")
    return root

def button(parent, text, command):
    return tk.Button(parent, text=text, command=command, bg=ACCENT, fg=TEXT,
                     activebackground="#FFC866", font=BOLD, relief="flat",
                     cursor="hand2", padx=18, pady=8)