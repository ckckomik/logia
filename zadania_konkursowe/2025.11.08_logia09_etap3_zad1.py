from math import *

def zliczanie(powierzchnia):
    x1 = powierzchnia[0]
    y1 = powierzchnia[1]
    x2 = powierzchnia[2]
    y2 = powierzchnia[3]
    liczba_wierszy = abs(y1 - y2)
    liczba_elementow = abs(x1 - x2)
    return liczba_wierszy * liczba_elementow

def ILEN(n,mapa):
    wynik = [0,0,0]
    dl = len(mapa)
    pozost = n * n
    for i in range(dl):
        poziom = mapa[i][4]
        zlicz = zliczanie(mapa[i])
        wynik[poziom - 1] += zlicz
        pozost -= zlicz  
    wynik[0] += pozost
    return wynik


print(ILEN(4,[[0,0,4,4,2]]))
print(ILEN(3,[[0,0,1,1,3],[2,2,3,3,2]]))
print(ILEN(4,[[0,0,1,2,2],[0,1,3,2,2],[3,3,4,4,3]]))



































































