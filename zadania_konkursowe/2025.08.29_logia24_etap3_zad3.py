from math import *

def zdekoduj_trasy(opisy_tras):
    najw = 0
    for i in range(len(opisy_tras)):
        najw = max(najw,max(opisy_tras[i]))
    przystanki = [[] for m in range(najw + 1)]

    for opis in opisy_tras:
        for i in range(len(opis)):
            if i == 0:
                przystanki[opis[i]].append(opis[i + 1])
            elif i == len(opis) - 1:
                przystanki[opis[i]].append(opis[i - 1])
            else:
                przystanki[opis[i]].append(opis[i + 1])
                przystanki[opis[i]].append(opis[i - 1])
                
    return przystanki


def komunikacja():
    trasy = [[7,1,2],[2,3,4,5],[3,5,6]]
    
    print(zdekoduj_trasy(trasy))











komunikacja()
