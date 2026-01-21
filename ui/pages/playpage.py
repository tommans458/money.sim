import tkinter as tk
from ui.pages import show_page


def build_play_page(frame, callbacks):
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure((0, 1, 2), weight=1)

    title = tk.Label(
        frame,
        text="Money Clicker",
        font=("Cascadia Code", 36)
    )
    title.grid(row=0, column=0, sticky="s")

    play_button = tk.Button(
        frame,
        text="Play",
        font=("Cascadia Code", 20),
        bg="#00c800",
        command=lambda: (
            show_page("main"),
            callbacks["start_passive"]()
        )
    )
    play_button.grid(row=1, column=0, sticky="n", ipadx=40, ipady=20)
