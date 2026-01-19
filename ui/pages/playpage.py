import tkinter as tk
from ui.layout import add_widget
from ui.pages import show_page


def build_play_page(frame, callbacks=None):
    """Build the play/menu page."""
    
    # ===== TITLE =====
    maintitle = tk.Label(frame, text="Money Clicker")
    add_widget(
        frame,
        maintitle,
        0.5, 0.15, 1000, 200,
        "center",
        "Cascadia Code",
        35
    )

    # ===== PLAY BUTTON =====
    def on_play():
        show_page("main")
        if callbacks and "start_game" in callbacks:
            callbacks["start_game"]()
    
    playbutton = tk.Button(
        frame,
        text="Play",
        bg="#00c800",
        bd=2,
        relief="solid",
        command=on_play
    )
    add_widget(
        frame,
        playbutton,
        0.5, 0.5, 300, 150,
        "center",
        "Cascadia Code",
        20
    )
