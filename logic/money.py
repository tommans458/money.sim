class MoneyEvent:
    def __init__(self):
        # main operations
        self.cashadder = 1  # starting adder
        self.totalcash = 0  # starting cash
        self.addmulti = 1  # multiplier for cashadder
        self.passiveincome = 0  # starting passive earnings
        self.earnpassively = False

        # upgrade operations
        self.upgrmulticounter = 0
        self.upgrincrmulticounter = 0
        self.multiearncost = 50
        self.incrmulticost = 100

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
