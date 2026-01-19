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
    cash.earnpassively = True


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


callbacks = {
    "add_cash": add_cash,
    "start_game": start_earn_passive,
    "try_purchase": try_purchase,
    "toggle_upgradepanel": toggle_upgradepanel,
}

# ===== BUILD PAGES =====
play_frame = create_page(container, "play")
main_frame = create_page(container, "main")

build_play_page(play_frame, callbacks)
build_main_page(main_frame, cash, state, callbacks)

# ===== RESIZE HANDLER =====
container.bind("<Configure>", lambda event: resize_widgets(event, basewidth, baseheight))

# ===== START PAGE =====
show_page("play")

root.mainloop()