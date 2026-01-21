import tkinter as tk
from ui.panels.mainpage_panel.upgradepanel import build_upgrade_panel


def build_main_page(frame, cash, state, callbacks):
    frame.columnconfigure((0, 1, 2), weight=1)
    frame.rowconfigure((0, 1, 2), weight=1)

    cash_label = tk.Label(
        frame,
        textvariable=state["cashvar"],
        font=("Cascadia Code", 42)
    )
    cash_label.grid(row=0, column=1, sticky="n")

    cash_button = tk.Button(
        frame,
        text="$$$",
        font=("Cascadia Code", 48),
        bg="yellow",
        command=callbacks["add_cash"]
    )
    cash_button.grid(row=1, column=1, ipadx=40, ipady=20)

    upgrade_panel = build_upgrade_panel(frame, state, callbacks)

    def toggle():
        if upgrade_panel.winfo_ismapped():
            upgrade_panel.grid_remove()
        else:
            upgrade_panel.grid(row=1, column=0, sticky="nsew", padx=10)

    tk.Button(
        frame,
        text="Upgrades",
        bg="#98D18D",
        font=("Cascadia Code", 14),
        command=toggle
    ).grid(row=0, column=0, sticky="w", padx=10)
