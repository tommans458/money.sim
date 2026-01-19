import tkinter as tk
from tkinter import font
import time

# ===== BASE RESOLUTION =====
basewidth = 1600
baseheight = 900

root = tk.Tk()
root.title("Money Clicker")
root.geometry("1600x900")

# ===== LOGIC =====
class moneyevent():
    def __init__(self):

        # init main_operations
        self.cashadder = 1  # starting adder
        self.totalcash = 0  # starting cash
        self.addmulti = 1  # multiplier for cashadder
        self.passiveincome = 0 # starting passive earnings
        self.earnpassively = False

        # init upgrade_operations
        self.upgrmulticounter = 0
        self.upgrincrmulticounter = 0
        self.multiearncost = 50
        self.incrmulticost = 100


    # main operations
    def cash_add(self):
        self.totalcash += self.cashadder
        return self.totalcash

    def add_multi(self): # (upgrade 1)
        self.cashadder = self.cashadder + self.addmulti
        self.upgrmulticounter += 1

    def change_multi(self): # (upgrade 2)
        self.addmulti *= 1.4
        self.upgrincrmulticounter += 1

    def get_cash(self):
        return self.totalcash
    
    def passive_earnings(self):
        if self.earnpassively:
            self.passiveincome += 1

    # upgrade operations
    def multiupgr1(self):
        self.multiearncost *= 2

    def multiupgr2(self):
        self.incrmulticost *= 2.5

    def checkbalance(self, upgrade):
        if self.totalcash >= upgrade:
            self.totalcash -= upgrade
            return True
        elif self.totalcash < upgrade:
            return False
        
cash = moneyevent()

cashvar = tk.StringVar(master=root, value=f"${cash.totalcash:.2f}")

upgr1countlabelstrvar = tk.StringVar(master=root, value=f"Upgrades purchased: {cash.upgrmulticounter}")
upgr2countlabelstrvar = tk.StringVar(master=root, value=f"Upgrades purchased: {cash.upgrincrmulticounter}")
upgr1costlabelstrvar = tk.StringVar(master=root, value=f"Cost: ${cash.multiearncost:.2f}")
upgr2costlabelstrvar = tk.StringVar(master=root, value=f"Cost: ${cash.incrmulticost:.2f}")
upgr1vallabelstrvar = tk.StringVar(master=root, value=f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}")
upgr2vallabelstrvar = tk.StringVar(master=root, value=f"{cash.addmulti:.2f} -> {cash.addmulti * 1.4:.2f}")

def add_cash():
    cash.cash_add()
    cashvar.set(f"${cash.totalcash:.2f}")

def start_earn_passive():
    cash.earnpassively = True

def updateupgrade_labels(upgrade):
    # Update only the UI labels for the given upgrade (no state changes)
    if upgrade == 1:
        upgr1countlabelstrvar.set(value=f"Upgrades purchased: {cash.upgrmulticounter}")
        upgr1costlabelstrvar.set(value=f"Cost: ${cash.multiearncost:.2f}")
        upgr1vallabelstrvar.set(value=f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}")
    elif upgrade == 2:
        upgr2countlabelstrvar.set(value=f"Upgrades purchased: {cash.upgrincrmulticounter}")
        upgr2costlabelstrvar.set(value=f"Cost: ${cash.incrmulticost:.2f}")
        upgr2vallabelstrvar.set(value=f"{cash.addmulti:.2f} -> {cash.addmulti * 1.2:.2f}")
        upgr1vallabelstrvar.set(value=f"{cash.cashadder:.2f} -> {cash.cashadder + cash.addmulti:.2f}")



def try_purchase(upgrade):
    """Attempt to purchase the given upgrade (1 or 2)."""
    if upgrade == 1:
        cost = cash.multiearncost
        if cash.checkbalance(cost):
            cash.add_multi()
            cash.multiupgr1()
            # update UI
            cashvar.set(f"${cash.totalcash:.2f}")
            updateupgrade_labels(1)
    elif upgrade == 2:
        cost = cash.incrmulticost
        if cash.checkbalance(cost):
            cash.change_multi()
            cash.multiupgr2()
            # update UI
            cashvar.set(f"${cash.totalcash:.2f}")
            updateupgrade_labels(2)



# ===== PAGE CONTAINER =====
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# ===== PAGE STORAGE =====
pages = {}

# ===== WIDGET STORAGE =====
widgets = []

# ===== PAGE CREATOR =====
def create_page(name):
    frame = tk.Frame(container)
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)
    pages[name] = frame
    return frame

def show_page(name):
    pages[name].tkraise()

# ===== WIDGET ADDER =====
def add_widget(parent, widget, x, y, w, h, a, tf, ts):
    widget_font = font.Font(family=tf, size=ts)
    widget.config(font=widget_font)

    widgets.append((widget, widget_font, x, y, w, h, a, ts))
    widget.place(relx=x, rely=y, width=w, height=h, anchor=a)

# ===== PAGES =====
playframe = create_page("play")
mainframe = create_page("main")

# ===== PLAY PAGE =====
maintitle = tk.Label(playframe, text="Money Clicker")
add_widget(
    playframe,
    maintitle,
    0.5, 0.15, 1000, 200,
    "center",
    "Cascadia Code",
    35
)

playbutton = tk.Button(
    playframe,
    text="Play",
    bg="#00c800",
    bd=2,
    relief="solid",
    command=lambda: (show_page("main"), start_earn_passive())
)
add_widget(
    playframe,
    playbutton,
    0.5, 0.5, 300, 150,
    "center",
    "Cascadia Code",
    20
)

# ===== MAIN PAGE =====


moneylabel = tk.Label(
    mainframe,
    textvariable=cashvar,
    bg=mainframe.cget("bg"),
    bd=0,
    highlightthickness=0,
    relief="flat"
)
add_widget(
    mainframe,
    moneylabel,
    0.5, 0.1, 1400, 200,
    "center",
    "Cascadia Code",
    70
)

moneybutton = tk.Button(
    mainframe,
    text="$$$",
    bg="#FFFF00",
    bd=2,
    relief="solid",
    command=add_cash
)
add_widget(
    mainframe,
    moneybutton,
    0.5, 0.5, 350, 200,
    "center",
    "Cascadia Code",
    100
)

# ===== MAIN PANEL SYSTEM =====
mainpanelboolean = False
mainpanel_container = tk.Frame(mainframe)
mainpanel_container.place(relx=0, rely=0, relwidth=1, relheight=1)
# keep the container visually behind so it doesn't cover content
mainpanel_container.config(bg=mainframe.cget("bg"))
mainpanel_container.lower()

mainpanels = {}

def create_panel(name, parent=None):
    if parent is None:
        parent = mainpanel_container
    frame = tk.Frame(parent, bg="#a0a0a0", bd=3, relief="solid")
    mainpanels[name] = frame
    return frame

def show_panel(name):
    if not mainpanelboolean:
        mainpanels[name].tkraise()


def hide_panels():
    # kept for compatibility but not used; individual panels are hidden
    return


def toggle_mainpanel():
    """Toggle only the 'upgrade' panel: place it or remove it."""
    global mainpanelboolean
    panel = mainpanels.get("upgrade")
    if panel is None:
        return

    if not mainpanelboolean:
        panel.place(relx=0.2, rely=0.6, width=500, height=500, anchor="center")
        # ensure the upgrade panel is above other widgets (like the money label)
        panel.lift()
        mainpanelboolean = True
    else:
        panel.place_forget()
        mainpanelboolean = False


upgradepanel = create_panel("upgrade", parent=mainframe)

upgradepanelbutton = tk.Button(
    mainframe,
    text="Upgrades",
    bg="#98D18D",
    bd=2,
    relief="solid",
    command=toggle_mainpanel
)
add_widget(
    mainframe,
    upgradepanelbutton,
    0.2, 0.25, 300, 100,
    "center",
    "Cascadia Code",
    20
)

upgradebuttonI = tk.Button(
    upgradepanel,
    text="Upgrade I",
    bg="#00c800",
    bd=2,
    relief="solid",
    command=lambda: try_purchase(1)
)
add_widget(
    upgradepanel,
    upgradebuttonI,
    0.5, 0.1, 400, 50,
    "center",
    "Cascadia Code",
    20
)

upgradebuttonII = tk.Button(
    upgradepanel,
    text="Upgrade II",
    bg="#00c800",
    bd=2,
    relief="solid",
    command=lambda: try_purchase(2)
)
add_widget(
    upgradepanel,
    upgradebuttonII,
    0.5, 0.4, 400, 50,
    "center",
    "Cascadia Code",
    20
)

upgradebuttonIII = tk.Button(
    upgradepanel,
    text="Upgrade III (placeholder)",
    bg="#00c800",
    bd=2,
    relief="solid"
)
add_widget(
    upgradepanel,
    upgradebuttonIII,
    0.5, 0.7, 400, 50,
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

upgradecounterlabelI = tk.Label(
    upgradepanel,
    textvariable=upgr1countlabelstrvar,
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

upgradecounterlabelII = tk.Label(
    upgradepanel,
    textvariable=upgr2countlabelstrvar,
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

upgradecounterlabelIII = tk.Label(
    upgradepanel,
    text="Upgrades Purchased: 0",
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

upgradecostlabelI = tk.Label(
    upgradepanel,
    textvariable=upgr1costlabelstrvar,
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

upgradecostlabelII = tk.Label(
    upgradepanel,
    textvariable=upgr2costlabelstrvar,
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

upgradecostlabelIII = tk.Label(
    upgradepanel,
    text="Cost: _",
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

upgradevaluelabelI = tk.Label(
    upgradepanel,
    textvariable=upgr1vallabelstrvar,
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
upgradevaluelabelII = tk.Label(
    upgradepanel,
    textvariable=upgr2vallabelstrvar,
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
upgradevaluelabelIII = tk.Label(
    upgradepanel,
    text="Value: _",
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

# ===== RESIZE HANDLER =====
def resize(event):
    scale_x = event.width / basewidth
    scale_y = event.height / baseheight
    scale = min(scale_x, scale_y)

    for widget, widget_font, x, y, w, h, a, ts in widgets:
        widget.place(
            relx=x,
            rely=y,
            width=int(w * scale),
            height=int(h * scale),
            anchor=a
        )

        new_size = max(8, int(ts * scale))
        widget_font.configure(size=new_size)

container.bind("<Configure>", resize)

# ===== START PAGE =====
show_page("play")

root.after(1000, cash.passive_earnings())
root.mainloop()