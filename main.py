import tkinter as tk
from tkinter import ttk
from tkinter import font

basewidth = 1600
baseheight = 900

root = tk.Tk()
root.title("UI Example")
root.geometry("1600x900")

# widget adder
widgets = []

def add_widget(widget, x, y, w, h, a, tf, ts):
    widget_font = font.Font(family=tf, size=ts)
    widget.config(font=widget_font)

    widgets.append((widget, x, y, w, h, a, ts))
    widget.place(relx=x, rely=y, width=w, height=h, anchor=a)



#//FRAMES\\#

#// play frame
playframe = tk.Frame(root)
playframe.pack(fill="both", expand=True)

# play button
playbutton = tk.Button(playframe, text="Play", bg="#00c800", bd=2, relief="solid")
add_widget(playbutton, .5, .5, 300, 150, "center", "Cascadia Code", 20)




# Resize handler
def resize(event):
    scale_x = event.width / basewidth
    scale_y = event.height / baseheight
    scale = min(scale_x, scale_y)

    for widget, x, y, w, h, ts in widgets:
        widget.place(
            x=int(x * scale_x),
            y=int(y * scale_y),
            width=int(w * scale_x),
            height=int(h * scale_y),
            new_size = max(8, int(ts * scale))
        )


playframe.bind("<Configure>", resize)



root.mainloop()