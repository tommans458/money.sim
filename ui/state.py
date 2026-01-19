import tkinter as tk


def init_state(root, cash):
    """Initialize state variables for the UI."""

    def upgr3valstrvar():
        if cash.passiveincome == 0:
            return f"{cash.passiveincome:.2f} -> {cash.passiveincome + 10:.2f}"
        else:
            return f"{cash.passiveincome:.2f} -> {cash.passiveincome * 2.5:.2f}"


    state = {
        "cashvar": tk.StringVar(master=root, value=f"${cash.totalcash:.2f}"),
        "upgr1countlabelstrvar": tk.StringVar(master=root, value=f"Upgrades purchased: {cash.upgrmulticounter}"),
        "upgr2countlabelstrvar": tk.StringVar(master=root, value=f"Upgrades purchased: {cash.upgrincrmulticounter}"),
        "upgr3countlabelstrvar": tk.StringVar(master=root, value=f"Upgrades purchased: {cash.passivecounter}"),
        "upgr1costlabelstrvar": tk.StringVar(master=root, value=f"Cost: ${cash.multiearncost:.2f}"),
        "upgr2costlabelstrvar": tk.StringVar(master=root, value=f"Cost: ${cash.incrmulticost:.2f}"),
        "upgr3costlabelstrvar": tk.StringVar(master=root, value=f"Cost: ${cash.passivecost}"),
        "upgr1vallabelstrvar": tk.StringVar(master=root, value=f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}"),
        "upgr2vallabelstrvar": tk.StringVar(master=root, value=f"{cash.addmulti:.2f} -> {cash.addmulti * 1.4:.2f}"),
        "upgr3vallabelstrvar": tk.StringVar(master=root, value=upgr3valstrvar())
    }
    return state
