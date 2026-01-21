import time
import threading

class MoneyEvent:
    def __init__(self):
        # main operations
        self.cashadder = 1  # starting adder
        self.totalcash = 0  # starting cash
        self.addmulti = 1  # multiplier for cashadder
        self.passiveincome = 0  # starting passive earnings
        self.passivenextpay = 10
        self.earnpassively = False

        # upgrade operations
        self.upgrmulticounter = 0
        self.upgrincrmulticounter = 0
        self.passivecounter = 0
        self.multiearncost = 50
        self.incrmulticost = 100
        self.passivecost = 1000

    # main operations
    def cash_add(self):
        self.totalcash += self.cashadder
        return self.totalcash

    def add_multi(self):  # (upgrade 1)
        self.cashadder = self.cashadder + self.addmulti
        self.upgrmulticounter += 1

    def change_multi(self):  # (upgrade 2)
        self.addmulti *= 1.4
        self.upgrincrmulticounter += 1

    def get_cash(self):
        return self.totalcash

    def start_passive_thread(self):
        # Prevent multiple threads from being created
        if getattr(self, "_passive_thread_started", False):
            return

        self._passive_thread_started = True

        def _loop():
            while True:
                if self.passiveincome > 0:
                    self.totalcash += self.passiveincome
                time.sleep(1)

        thread = threading.Thread(target=_loop, daemon=True)
        thread.start()



    def upgrade_passive_counter(self):
        self.passivecounter += 1
        self.passivecost *= 2.7

    def upgrade_passive(self):
        self.passiveincome = self.passivenextpay
        self.passivenextpay *= 2.5

    def starting_passive_income(self):
        self.passiveincome += 10

    # upgrade operations
    def multiupgr1(self):
        self.multiearncost *= 2.1

    def multiupgr2(self):
        self.incrmulticost *= 2.4

    def checkbalance(self, upgrade):
        if self.totalcash >= upgrade:
            self.totalcash -= upgrade
            return True
        elif self.totalcash < upgrade:
            return False
