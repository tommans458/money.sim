import tkinter as tk

def build_upgrade_panel(parent, state, callbacks):
    panel = tk.Frame(parent, bd=3, relief="solid", bg="#b0b0b0")

    for c in range(4):
        panel.columnconfigure(c, weight=1)
    for r in range(4):
        panel.rowconfigure(r, weight=1)

    def upgrade_row(row, title, desc, count, cost, value, upgrade_id):
        tk.Button(
            panel,
            text=title,
            bg="#00c800",
            font=("Cascadia Code", 14),
            command=lambda: callbacks["try_purchase"](upgrade_id)
        ).grid(row=row, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        tk.Label(panel, text=desc).grid(row=row+1, column=0, sticky="w", padx=5)
        tk.Label(panel, textvariable=count).grid(row=row+1, column=1)
        tk.Label(panel, textvariable=cost).grid(row=row+1, column=2)
        tk.Label(panel, textvariable=value).grid(row=row+1, column=3)

    upgrade_row(
        0, "Upgrade I", "Increase cash per click",
        state["upgr1countlabelstrvar"],
        state["upgr1costlabelstrvar"],
        state["upgr1vallabelstrvar"],
        1
    )

    upgrade_row(
        2, "Upgrade II", "Multiply cash per click",
        state["upgr2countlabelstrvar"],
        state["upgr2costlabelstrvar"],
        state["upgr2vallabelstrvar"],
        2
    )

    upgrade_row(
    5,  # row index (next free slot)
    "Upgrade III",
    "Earn passive income over time",
    state["upgr3countlabelstrvar"],
    state["upgr3costlabelstrvar"],
    state["upgr3vallabelstrvar"],
    3
)


    return panel
