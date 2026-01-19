import tkinter as tk
from ui.layout import add_widget

def build_upgrade_panel(upgradepanel, cash, state, callbacks):
    """Build the upgrade panel."""
    


    # ===== UPGRADE I =====
    upgradebuttonI = tk.Button(
        upgradepanel,
        text="Upgrade I",
        bg="#00c800",
        bd=2,
        relief="solid",
        command=lambda: callbacks["try_purchase"](1)
    )
    add_widget(
        upgradepanel,
        upgradebuttonI,
        0.5, 0.1, 400, 50,
        "center",
        "Cascadia Code",
        20
    )

    upgradelabelI = tk.Label(
        upgradepanel,
        text="Increases cash per click",
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=180
    )
    add_widget(
        upgradepanel,
        upgradelabelI,
        0.5, 0.2, 200, 50,
        "ne",
        "Cascadia Code",
        10
    )

    upgradecounterlabelI = tk.Label(
        upgradepanel,
        textvariable=state["upgr1countlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecounterlabelI,
        0.6, 0.2, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradecostlabelI = tk.Label(
        upgradepanel,
        textvariable=state["upgr1costlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecostlabelI,
        0.75, 0.2, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradevaluelabelI = tk.Label(
        upgradepanel,
        textvariable=state["upgr1vallabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=70
    )
    add_widget(
        upgradepanel,
        upgradevaluelabelI,
        0.9, 0.2, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    # ===== UPGRADE II =====
    upgradebuttonII = tk.Button(
        upgradepanel,
        text="Upgrade II",
        bg="#00c800",
        bd=2,
        relief="solid",
        command=lambda: callbacks["try_purchase"](2)
    )
    add_widget(
        upgradepanel,
        upgradebuttonII,
        0.5, 0.4, 400, 50,
        "center",
        "Cascadia Code",
        20
    )

    upgradelabelII = tk.Label(
        upgradepanel,
        text="Multiplies cash per click",
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=180
    )
    add_widget(
        upgradepanel,
        upgradelabelII,
        0.5, 0.5, 200, 50,
        "ne",
        "Cascadia Code",
        10
    )

    upgradecounterlabelII = tk.Label(
        upgradepanel,
        textvariable=state["upgr2countlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecounterlabelII,
        0.6, 0.5, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradecostlabelII = tk.Label(
        upgradepanel,
        textvariable=state["upgr2costlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecostlabelII,
        0.75, 0.5, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradevaluelabelII = tk.Label(
        upgradepanel,
        textvariable=state["upgr2vallabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=70
    )
    add_widget(
        upgradepanel,
        upgradevaluelabelII,
        0.9, 0.5, 80, 50,
        "n",
        "Cascadia Code",
        5
    )



    # ===== UPGRADE III =====
    upgradebuttonIII = tk.Button(
        upgradepanel,
        text="Upgrade III",
        bg="#00c800",
        bd=2,
        relief="solid",
        command=lambda: callbacks["try_purchase"](3)
    )
    add_widget(
        upgradepanel,
        upgradebuttonIII,
        0.5, 0.7, 400, 50,
        "center",
        "Cascadia Code",
        20
    )

    upgradelabelIII = tk.Label(
        upgradepanel,
        text="Earn passive income over time",
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=180
    )
    add_widget(
        upgradepanel,
        upgradelabelIII,
        0.5, 0.8, 200, 50,
        "ne",
        "Cascadia Code",
        10
    )

    upgradecounterlabelIII = tk.Label(
        upgradepanel,
        textvariable=state["upgr3countlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecounterlabelIII,
        0.6, 0.8, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradecostlabelIII = tk.Label(
        upgradepanel,
        textvariable=state["upgr3costlabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=60
    )
    add_widget(
        upgradepanel,
        upgradecostlabelIII,
        0.75, 0.8, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    upgradevaluelabelIII = tk.Label(
        upgradepanel,
        textvariable=state["upgr3vallabelstrvar"],
        bg="#FFFFFF",
        bd=2,
        highlightthickness=0,
        relief="solid",
        wraplength=70
    )
    add_widget(
        upgradepanel,
        upgradevaluelabelIII,
        0.9, 0.8, 80, 50,
        "n",
        "Cascadia Code",
        5
    )

    return upgradepanel
