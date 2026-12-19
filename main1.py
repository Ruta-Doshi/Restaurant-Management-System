import tkinter as tk
from tkinter import ttk
import math

# ---------- COLORS ----------
NAVY = "#172554"
BLUE = "#3B82F6"
ORANGE = "#F97316"
BG = "#F1F5F9"
WHITE = "#FFFFFF"
TEXT = "#1E293B"
MUTED = "#64748B"

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("2D Transformation Visualizer")
root.geometry("1100x800")
root.minsize(950, 720)
root.configure(bg=BG)

# ---------- HEADER ----------
header = tk.Frame(root, bg=NAVY, height=85)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="2D TRANSFORMATION VISUALIZER",
    font=("Arial", 22, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(pady=(15, 3))

tk.Label(
    header,
    text="Interactive Computer Graphics Project",
    font=("Arial", 10),
    bg=NAVY,
    fg="#CBD5E1"
).pack()

# ---------- STYLE ----------
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    padding=5,
    font=("Arial", 10)
)

# ---------- MAIN CONTENT ----------
# ---------- SCROLLABLE MAIN CONTENT ----------

# Main container
main_container = tk.Frame(root, bg=BG)
main_container.pack(fill="both", expand=True)

# Canvas for scrolling
main_canvas = tk.Canvas(
    main_container,
    bg=BG,
    highlightthickness=0
)
main_canvas.pack(
    side="left",
    fill="both",
    expand=True
)

# Vertical scrollbar
scrollbar = ttk.Scrollbar(
    main_container,
    orient="vertical",
    command=main_canvas.yview
)
scrollbar.pack(side="right", fill="y")

main_canvas.configure(
    yscrollcommand=scrollbar.set
)

# Content frame inside the scrolling canvas
content = tk.Frame(main_canvas, bg=BG)

content_window = main_canvas.create_window(
    (0, 0),
    window=content,
    anchor="nw"
)

# Update scrolling area when content changes
def update_scroll_region(event=None):
    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )

content.bind(
    "<Configure>",
    update_scroll_region
)

# Make content width match the window
def resize_content(event):
    main_canvas.itemconfigure(
        content_window,
        width=event.width
    )

main_canvas.bind(
    "<Configure>",
    resize_content
)

# Mouse-wheel scrolling (Windows)
def mouse_wheel(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

main_canvas.bind_all(
    "<MouseWheel>",
    mouse_wheel
)

# Content padding
content.pack_propagate(True)

# ---------- CONTROL PANEL ----------
panel = tk.Frame(
    content,
    bg=WHITE,
    highlightbackground="#CBD5E1",
    highlightthickness=1
)
panel.pack(fill="x", pady=(0, 12))

tk.Label(
    panel,
    text="TRANSFORMATION CONTROLS",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=NAVY
).grid(
    row=0, column=0, columnspan=4,
    sticky="w", padx=15, pady=(12, 8)
)

def add_label(text, row, column):
    tk.Label(
        panel,
        text=text,
        font=("Arial", 10),
        bg=WHITE,
        fg=TEXT
    ).grid(
        row=row, column=column,
        sticky="w", padx=15, pady=7
    )

def add_entry(default, row, column):
    entry = tk.Entry(
        panel,
        font=("Arial", 10),
        width=13,
        relief="solid",
        bd=1
    )
    entry.insert(0, default)
    entry.grid(
        row=row, column=column,
        sticky="w", padx=15, pady=7,
        ipady=4
    )
    return entry

# Shape selector
add_label("Select Shape", 1, 0)

shape_var = tk.StringVar(value="Triangle")
shape_menu = ttk.Combobox(
    panel,
    textvariable=shape_var,
    values=["Triangle", "Square", "Rectangle"],
    state="readonly",
    width=12
)
shape_menu.grid(row=1, column=1, sticky="w", padx=15, pady=7)

# Translation
add_label("Move X", 2, 0)
dx_entry = add_entry("0", 2, 1)

add_label("Move Y", 2, 2)
dy_entry = add_entry("0", 2, 3)

# Scaling and rotation
add_label("Scale", 3, 0)
scale_entry = add_entry("1", 3, 1)

add_label("Rotation (degrees)", 3, 2)
angle_entry = add_entry("0", 3, 3)

# Shearing
add_label("X-Shear", 4, 0)
shear_x_entry = add_entry("0", 4, 1)

add_label("Y-Shear", 4, 2)
shear_y_entry = add_entry("0", 4, 3)

for column in range(4):
    panel.grid_columnconfigure(column, weight=1)

# ---------- DRAWING AREA ----------
canvas_panel = tk.Frame(
    content,
    bg=WHITE,
    highlightbackground="#CBD5E1",
    highlightthickness=1
)
canvas_panel.pack(fill="both", expand=True)

tk.Label(
    canvas_panel,
    text="TRANSFORMATION CANVAS",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=NAVY
).pack(anchor="w", padx=15, pady=(12, 5))

canvas = tk.Canvas(
    canvas_panel,
    bg="#F8FAFC",
    highlightthickness=0,
    height=390
)
canvas.pack(fill="both", expand=True, padx=12, pady=8)

# ---------- REFLECTION SETTINGS ----------
reflect_x = False
reflect_y = False

# ---------- ORIGINAL SHAPE ----------
def get_shape():
    shape = shape_var.get()

    if shape == "Triangle":
        return [(0, -60), (-50, 40), (50, 40)]

    if shape == "Square":
        return [
            (-40, -40), (40, -40),
            (40, 40), (-40, 40)
        ]

    return [
        (-60, -35), (60, -35),
        (60, 35), (-60, 35)
    ]

# ---------- COORDINATE GRID ----------
def draw_axes(cx, cy, width, height):
    # Grid lines
    for x in range(0, width, 25):
        canvas.create_line(
            x, 0, x, height,
            fill="#E2E8F0"
        )

    for y in range(0, height, 25):
        canvas.create_line(
            0, y, width, y,
            fill="#E2E8F0"
        )

    # Main axes
    canvas.create_line(
        0, cy, width, cy,
        fill="#64748B", width=2
    )

    canvas.create_line(
        cx, 0, cx, height,
        fill="#64748B", width=2
    )

    canvas.create_text(
        width - 20, cy - 12,
        text="X", fill=NAVY,
        font=("Arial", 10, "bold")
    )

    canvas.create_text(
        cx + 12, 12,
        text="Y", fill=NAVY,
        font=("Arial", 10, "bold")
    )

    canvas.create_text(
        cx + 12, cy + 12,
        text="O", fill=MUTED
    )

# ---------- DRAW SHAPE ----------
def draw_shape(points, color, cx, cy):
    screen_points = []

    for x, y in points:
        screen_points.extend([
            cx + x,
            cy - y
        ])

    canvas.create_polygon(
        screen_points,
        fill=color,
        outline="#0F172A",
        width=2
    )

# ---------- APPLY TRANSFORMATIONS ----------
def draw():
    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    if width < 100 or height < 100:
        return

    cx = width / 2
    cy = height / 2

    draw_axes(cx, cy, width, height)

    try:
        dx = float(dx_entry.get())
        dy = float(dy_entry.get())
        scale = float(scale_entry.get())
        angle = float(angle_entry.get())
        shear_x = float(shear_x_entry.get())
        shear_y = float(shear_y_entry.get())

        values = [
            dx, dy, scale, angle,
            shear_x, shear_y
        ]

        if not all(math.isfinite(v) for v in values):
            raise ValueError

        if scale <= 0:
            status.config(
                text="Scale must be greater than zero.",
                fg="#DC2626"
            )
            return

    except ValueError:
        status.config(
            text="Enter valid finite numbers in all fields.",
            fg="#DC2626"
        )
        return

    rad = math.radians(angle)
    original = get_shape()
    transformed = []

    for x, y in original:

        # 1. Reflection
        if reflect_x:
            y = -y

        if reflect_y:
            x = -x

        # 2. Shearing (use original x and y for both calculations)
        x, y = (
            x + shear_x * y,
            y + shear_y * x
        )

        # 3. Scaling
        x *= scale
        y *= scale

        # 4. Rotation
        new_x = (
            x * math.cos(rad)
            - y * math.sin(rad)
        )

        new_y = (
            x * math.sin(rad)
            + y * math.cos(rad)
        )

        # 5. Translation
        new_x += dx
        new_y += dy

        transformed.append((new_x, new_y))

    # Draw original and transformed shapes
    draw_shape(original, BLUE, cx, cy)
    draw_shape(transformed, ORANGE, cx, cy)

    status.config(
        text=(
            f"Shape: {shape_var.get()} | "
            f"Rotation: {angle}° | Scale: {scale} | "
            f"X Reflection: {'ON' if reflect_x else 'OFF'} | "
            f"Y Reflection: {'ON' if reflect_y else 'OFF'}"
        ),
        fg="#15803D"
    )

# ---------- BUTTON FUNCTIONS ----------
def toggle_reflect_x():
    global reflect_x
    reflect_x = not reflect_x
    draw()

def toggle_reflect_y():
    global reflect_y
    reflect_y = not reflect_y
    draw()

def reset():
    global reflect_x, reflect_y

    reflect_x = False
    reflect_y = False

    for entry, value in [
        (dx_entry, "0"),
        (dy_entry, "0"),
        (scale_entry, "1"),
        (angle_entry, "0"),
        (shear_x_entry, "0"),
        (shear_y_entry, "0")
    ]:
        entry.delete(0, tk.END)
        entry.insert(0, value)

    draw()

# ---------- BUTTON PANEL ----------
button_panel = tk.Frame(content, bg=BG)
button_panel.pack(fill="x", pady=10)

def make_button(text, command, color, foreground=WHITE):
    return tk.Button(
        button_panel,
        text=text,
        command=command,
        bg=color,
        fg=foreground,
        activebackground=color,
        activeforeground=foreground,
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=12,
        pady=9,
        cursor="hand2"
    )

make_button(
    "Apply Transformation",
    draw,
    BLUE
).pack(side="left", padx=(0, 8))

make_button(
    "Reset",
    reset,
    "#E2E8F0",
    TEXT
).pack(side="left", padx=8)

make_button(
    "Reflect X-axis",
    toggle_reflect_x,
    NAVY
).pack(side="left", padx=8)

make_button(
    "Reflect Y-axis",
    toggle_reflect_y,
    NAVY
).pack(side="left", padx=8)

# ---------- LEGEND ----------
legend = tk.Frame(content, bg=BG)
legend.pack(fill="x", pady=(0, 5))

tk.Label(
    legend,
    text="● Original Shape",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=BLUE
).pack(side="left", padx=(5, 18))

tk.Label(
    legend,
    text="● Transformed Shape",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=ORANGE
).pack(side="left")

# ---------- STATUS ----------
status = tk.Label(
    content,
    text="Ready. Enter values and click Apply Transformation.",
    font=("Arial", 10),
    bg=BG,
    fg=MUTED,
    anchor="w",
    wraplength=1000
)
status.pack(fill="x", pady=(4, 8))

# Redraw on shape selection or canvas resizing
shape_menu.bind(
    "<<ComboboxSelected>>",
    lambda event: draw()
)

canvas.bind(
    "<Configure>",
    lambda event: draw()
)

# ---------- START ----------
root.after(100, draw)
root.mainloop()