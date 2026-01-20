from tkinter import font

# Global widget storage
_widgets = []
_current_width = 1600
_current_height = 900


def add_widget(parent, widget, x, y, w, h, a, tf, ts):
    """Add a widget to a parent and store it for resizing."""
    widget_font = font.Font(family=tf, size=ts)
    widget.config(font=widget_font)

    _widgets.append((widget, widget_font, x, y, w, h, a, ts))
    widget.place(relx=x, rely=y, width=w, height=h, anchor=a)


def resize_widgets(event, basewidth, baseheight):
    """Resize all widgets based on actual window resolution."""
    global _current_width, _current_height
    
    # Store the current window resolution
    _current_width = event.width
    _current_height = event.height
    
    # Calculate scale based on both axes independently
    scale_x = event.width / basewidth
    scale_y = event.height / baseheight
    
    # Use the smaller scale to maintain aspect ratio without distortion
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
