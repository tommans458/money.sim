import tkinter as tk
from ui.layout import add_widget
from ui.panels.mainpage_panel.upgradepanel import build_upgrade_panel


def build_main_page(frame, cash, state, callbacks):
    """Build the main game page."""
    
    # ===== MONEY LABEL =====
    moneylabel = tk.Label(
        frame,
        textvariable=state["cashvar"],
        bg=frame.cget("bg"),
        bd=0,
        highlightthickness=0,
        relief="flat"
    )
    add_widget(
        frame,
        moneylabel,
        0.5, 0.1, 1400, 200,
        "center",
        "Cascadia Code",
        70
    )

    # ===== MONEY BUTTON =====
    moneybutton = tk.Button(
        frame,
        text="$$$",
        bg="#FFFF00",
        bd=2,
        relief="solid",
        command=callbacks["add_cash"]
    )
    add_widget(
        frame,
        moneybutton,
        0.5, 0.5, 350, 200,
        "center",
        "Cascadia Code",
        100
    )

    # ===== UPGRADES BUTTON =====
    upgradepanel = tk.Frame(frame, bg="#a0a0a0", bd=3, relief="solid")
    
    upgradepanel_button = tk.Button(
        frame,
        text="Upgrades",
        bg="#98D18D",
        bd=2,
        relief="solid",
        command=lambda: callbacks["toggle_upgradepanel"](upgradepanel)
    )
    add_widget(
        frame,
        upgradepanel_button,
        0.2, 0.25, 300, 100,
        "center",
        "Cascadia Code",
        20
    )

    # ===== UPGRADE PANEL =====
    build_upgrade_panel(upgradepanel, cash, state, callbacks)
