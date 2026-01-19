import tkinter as tk

# Global storage
_pages = {}


def create_page(container, name):
    """Create a page frame and store it."""
    frame = tk.Frame(container)
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)
    _pages[name] = frame
    return frame


def show_page(name):
    """Display a page by name."""
    _pages[name].tkraise()
