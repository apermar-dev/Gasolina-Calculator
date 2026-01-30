class Gasolina:

    def __init__(self,gas = 7/100, price=1.4):
        self.km = 0
        self.gas = gas
        self.price = price
    
    # --------------------
    # KM
    # --------------------
    def setKm(self, km):
        try: 
            self.km = km
            if km <= 0:
                print("You must enter a valid km distance")
        except:
            print("An error has ocurred")
    
    def getKm(self):
        return self.km
    
    # --------------------
    # GAS
    # --------------------
    def setGas(self, gas):
        try: 
            self.gas = gas
            if gas <= 0:
                print("You must enter a valid gas distance")
        except:
            print("An error has ocurred")
    
    def getGas(self):
        return self.gas
    
    
    def startMessage(self):
        print()
        print("\t  ██████   █████  ███████  ██████  ██      ██ ███    ██  █████                      ")
        print("\t ██       ██   ██ ██      ██    ██ ██      ██ ████   ██ ██   ██                     ")
        print("\t ██   ███ ███████ ███████ ██    ██ ██      ██ ██ ██  ██ ███████                     ")
        print("\t ██    ██ ██   ██      ██ ██    ██ ██      ██ ██  ██ ██ ██   ██                     ")
        print("\t  ██████  ██   ██ ███████  ██████  ███████ ██ ██   ████ ██   ██                     ")
        print("\t                                                                                    ")
        print("\t                                                                                    ")
        print("\t  ██████  █████  ██       ██████ ██    ██ ██       █████  ████████  ██████  ██████  ")
        print("\t ██      ██   ██ ██      ██      ██    ██ ██      ██   ██    ██    ██    ██ ██   ██ ")
        print("\t ██      ███████ ██      ██      ██    ██ ██      ███████    ██    ██    ██ ██████  ")
        print("\t ██      ██   ██ ██      ██      ██    ██ ██      ██   ██    ██    ██    ██ ██   ██ ")
        print("\t  ██████ ██   ██ ███████  ██████  ██████  ███████ ██   ██    ██     ██████  ██   ██ ")
        print()
        print()

    def divider(self):
        # TODO Set a for loop to print a divider according to the console width
        print("--------------------------------------------------------------------------------")
        print()
        print()
        




