
def DROGA(drogowskazy):
    wyniki = []

    def rekurencja(drogowskazy,czas,polozenie):
        if polozenie == "s":
            wyniki.append(czas)
            return
        for przejscie in drogowskazy:
            if przejscie[0] == polozenie:
                rekurencja(drogowskazy,czas + przejscie[2],przejscie[1])
        return
    
    rekurencja(drogowskazy,0,"d")
    print(min(wyniki))


DROGA([["d","p1",10],["d","p2",20],["p1","p3",20],["p2","p3",5],["p2","s",30],
      ["p3","s",5]])



