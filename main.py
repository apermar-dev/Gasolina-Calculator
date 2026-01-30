
from gasolina import Gasolina 


gs = Gasolina()

def main():
    gs.startMessage()
    gs.divider()
    askKM()
    print(gs.getKm())
    print(gs.getGas())
    

def askKM():
    ok = False
    
    while not ok:
        gs.setKm(float(input("Set km to travel: ")))
        if gs.getKm() > 0:
            ok = True

main()