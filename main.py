import tkinter as tk
from logic.money import MoneyEvent
from ui.state import init_state
from ui.layout import resize_widgets
from ui.pages import create_page, show_page
from ui.pages.playpage import build_play_page
from ui.pages.mainpage import build_main_page

# ===== BASE RESOLUTION =====
basewidth = 1600
baseheight = 900

# ===== INITIALIZE ROOT =====
root = tk.Tk()
root.title("Money Clicker")
root.geometry("1600x900")

# ===== INITIALIZE GAME LOGIC =====
cash = MoneyEvent()
state = init_state(root, cash)

# ===== PAGE CONTAINER =====
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# ===== PANEL STATE =====
upgrade_panel_visible = False
upgrade_panel = None


# ===== CALLBACKS =====
def add_cash():
    """Handle cash button click."""
    cash.cash_add()
    state["cashvar"].set(f"${cash.totalcash:.2f}")


def start_earn_passive():
    """Start passive income."""
    if cash.earnpassively == False:
        cash.earnpassively = True
        return True
    elif cash.earnpassively == True:
        return False

def add_passive():
    """Handle passive cash per second"""
    cash.gain_passive_earnings()
    state["cashvar"].set(f"${cash.totalcash:.2f}")

def update_upgrade_labels(upgrade):
    """Update UI labels for the given upgrade."""
    if upgrade == 1:
        state["upgr1countlabelstrvar"].set(f"Upgrades purchased: {cash.upgrmulticounter}")
        state["upgr1costlabelstrvar"].set(f"Cost: ${cash.multiearncost:.2f}")
        state["upgr1vallabelstrvar"].set(f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}")
    elif upgrade == 2:
        state["upgr2countlabelstrvar"].set(f"Upgrades purchased: {cash.upgrincrmulticounter}")
        state["upgr2costlabelstrvar"].set(f"Cost: ${cash.incrmulticost:.2f}")
        state["upgr2vallabelstrvar"].set(f"{cash.addmulti:.2f} -> {cash.addmulti * 1.4:.2f}")
        state["upgr1vallabelstrvar"].set(f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}")
    elif upgrade == 3:
        state["upgr3countlabelstrvar"].set(f"Upgrades purchased: {cash.passivecounter}")
        state["upgr3costlabelstrvar"].set(f"Cost: ${cash.passivecost}")
        state["upgr3vallabelstrvar"].set(f"{cash.passiveincome:.2f} -> {cash.passiveincome * 2.5:.2f}")



def try_purchase(upgrade):
    """Attempt to purchase the given upgrade."""
    if upgrade == 1:
        cost = cash.multiearncost
        if cash.checkbalance(cost):
            cash.add_multi()
            cash.multiupgr1()
            # Update UI
            state["cashvar"].set(f"${cash.totalcash:.2f}")
            update_upgrade_labels(1)
    elif upgrade == 2:
        cost = cash.incrmulticost
        if cash.checkbalance(cost):
            cash.change_multi()
            cash.multiupgr2()
            # Update UI
            state["cashvar"].set(f"${cash.totalcash:.2f}")
            update_upgrade_labels(2)
    elif upgrade == 3:
        cost = cash.passivecost
        if cash.checkbalance(cost):
            if start_earn_passive():  # First time returns True
                cash.starting_passive_income()
                cash.gain_passive_earnings()
            else:  # Subsequent purchases
                cash.upgrade_passive()
            cash.upgrade_passive_counter()
            # Update UI
            state["cashvar"].set(f"${cash.totalcash:.2f}")
            update_upgrade_labels(3)


def toggle_upgradepanel(panel):
    """Toggle the upgrade panel visibility."""
    global upgrade_panel_visible
    if not upgrade_panel_visible:
        panel.place(relx=0.2, rely=0.6, width=500, height=500, anchor="center")
        panel.lift()
        upgrade_panel_visible = True
    else:
        panel.place_forget()
        upgrade_panel_visible = False


def update_cash_label():
    """Continuously update the cash label to reflect passive income changes."""
    state["cashvar"].set(f"${cash.totalcash:.2f}")
    root.after(1000, update_cash_label)  # Update every 100ms


callbacks = {
    "add_cash": add_cash,
    "start_passive": start_earn_passive,
    "try_purchase": try_purchase,
    "toggle_upgradepanel": toggle_upgradepanel,
}

# ===== BUILD PAGES =====
play_frame = create_page(container, "play")
main_frame = create_page(container, "main")

build_play_page(play_frame, callbacks)
build_main_page(main_frame, cash, state, callbacks)

# ===== RESIZE HANDLER =====
container = tk.Frame(root)
container.pack(fill="both", expand=True)
container.rowconfigure(0, weight=1)
container.columnconfigure(0, weight=1)


# ===== START PAGE =====
show_page("play")

# ===== START CASH LABEL UPDATE LOOP =====
update_cash_label()

root.mainloop()