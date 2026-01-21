import tkinter as tk

_pages = {}


def create_page(container, name):
    frame = tk.Frame(container)
    frame.grid(row=0, column=0, sticky="nsew")
    _pages[name] = frame
    return frame


def show_page(name):
    _pages[name].tkraise()
