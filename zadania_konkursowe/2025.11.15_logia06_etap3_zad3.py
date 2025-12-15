from math import *

def nakladanie(trawnik,x1,y1,x2,y2):
    for wiersz in range(y1,y2): 
        for el in range(x1,x2): 
            trawnik[wiersz][el] = 1
    return trawnik

def NIEPOKRYTE(um):
    trawnik = [[0 for j in range(20)]for i in range(20)]
    wynik = 20 * 20
    for i in range(len(um)):
        punkty = um[i]
        x1 = punkty[0]
        y1 = punkty[1]
        x2 = punkty[2]
        y2 = punkty[3]
        trawnik = nakladanie(trawnik,x1,y1,x2,y2)
    for wier in trawnik:
        wynik -= wier.count(1)
    print(wynik)
    

NIEPOKRYTE([[10,10,20,20],[0,0,20,10],[8,8,12,12]])

























