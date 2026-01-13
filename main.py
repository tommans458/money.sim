import tkinter as tk
from tkinter import font
import os, sys
if os.environ.get("DISPLAY", "") == "":
    print("No display found. Running in headless mode — exiting or using CLI fallback.")
    sys.exit(1)  # or implement CLI fallback
root = tk.Tk()

# ===== BASE RESOLUTION =====
basewidth = 1600
baseheight = 900

root.title("UI Example")
root.geometry("1600x900")

# ===== LOGIC =====
cash = 0
cash_var = tk.StringVar(value="Cash: 0")

def gain_cash():
    global cash
    cash += 1
    cash_var.set(f"Cash: {cash}")

# ===== PAGE CONTAINER =====
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# ===== PAGE STORAGE =====
pages = {}

# ===== WIDGET STORAGE =====
widgets = []

# ===== PAGE CREATOR =====
def create_page(name):
    frame = tk.Frame(container)
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)
    pages[name] = frame
    return frame

def show_page(name):
    pages[name].tkraise()

# ===== WIDGET ADDER =====
def add_widget(parent, widget, x, y, w, h, a, tf, ts):
    widget_font = font.Font(family=tf, size=ts)
    widget.config(font=widget_font)

    widgets.append((widget, widget_font, x, y, w, h, a, ts))
    widget.place(relx=x, rely=y, width=w, height=h, anchor=a)

# ===== PAGES =====
playframe = create_page("play")
mainframe = create_page("main")

# ===== PLAY PAGE =====
maintitle = tk.Label(playframe, text="Money Clicker")
add_widget(
    playframe,
    maintitle,
    0.5, 0.15, 1000, 200,
    "center",
    "Cascadia Code",
    35
)

playbutton = tk.Button(
    playframe,
    text="Play",
    bg="#00c800",
    bd=2,
    relief="solid",
    command=lambda: show_page("main")
)
add_widget(
    playframe,
    playbutton,
    0.5, 0.5, 300, 150,
    "center",
    "Cascadia Code",
    20
)

# ===== MAIN PAGE =====
moneylabel = tk.Label(
    mainframe,
    textvariable=cash_var
)
add_widget(
    mainframe,
    moneylabel,
    0.5, 0.25, 1400, 200,
    "center",
    "Cascadia Code",
    70
)

moneybutton = tk.Button(
    mainframe,
    text="$$$",
    bg="#FFFF00",
    bd=2,
    relief="solid",
    command=gain_cash
)
add_widget(
    mainframe,
    moneybutton,
    0.5, 0.5, 350, 200,
    "center",
    "Cascadia Code",
    100
)

upgradepanelbutton = tk.Button(
    mainframe,
    text="Upgrades",
    bg="#98D18D",
    bd=2,
    relief="solid"
)
add_widget(
    mainframe,
    upgradepanelbutton,
    0.2, 0.25, 300, 100,
    "center",
    "Cascadia Code",
    20
)

panel = tk.Frame(mainframe, bg="#A0A0A0", bd=3, relief="solid")
panel.place(
    relx=0.2,
    rely=0.5,
    width=500,
    height=500
)


# ===== RESIZE HANDLER =====
def resize(event):
    scale_x = event.width / basewidth
    scale_y = event.height / baseheight
    scale = min(scale_x, scale_y)

    for widget, widget_font, x, y, w, h, a, ts in widgets:
        widget.place(
            relx=x,
            rely=y,
            width=int(w * scale),
            height=int(h * scale),
            anchor=a
        )

        new_size = max(8, int(ts * scale))
        widget_font.configure(size=new_size)

container.bind("<Configure>", resize)

# ===== START PAGE =====
show_page("play")

root.mainloop()