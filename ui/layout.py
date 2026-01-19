from tkinter import font

# Global widget storage
_widgets = []


def add_widget(parent, widget, x, y, w, h, a, tf, ts):
    """Add a widget to a parent and store it for resizing."""
    widget_font = font.Font(family=tf, size=ts)
    widget.config(font=widget_font)

    _widgets.append((widget, widget_font, x, y, w, h, a, ts))
    widget.place(relx=x, rely=y, width=w, height=h, anchor=a)


def resize_widgets(event, basewidth, baseheight):
    """Resize all widgets based on window size."""
    scale_x = event.width / basewidth
    scale_y = event.height / baseheight
    scale = min(scale_x, scale_y)

    for widget, widget_font, x, y, w, h, a, ts in _widgets:
        widget.place(
            relx=x,
            rely=y,
            width=int(w * scale),
            height=int(h * scale),
            anchor=a
        )

        new_size = max(8, int(ts * scale))
        widget_font.configure(size=new_size)
