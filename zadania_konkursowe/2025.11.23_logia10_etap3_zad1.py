from turtle import *
from math import *
import copy
import random

def kw(b,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def spr_pion(wiersze,wier,kol,dl):
    for i in range(dl):
        wyzej = wier - 1 > -1 and wiersze[wier-1][kol] == "w"
        nizej = wier + 1 < 10 and wiersze[wier+1][kol] == "w"
        lewo = (i % 10 == 0) or (kol - 1 > -1 and wiersze[wier-1][kol ] == "w")
        prawo = (i % 9 == 0) or (kol + 1 < 10 and wiersze[wier][kol+1] == "w")
        skos_gora_lewo = (wier - 1 > -1 and kol - 1 > -1 and wiersze[wier-1][kol-1] == "w") or (i % 10 == 0) or wier == 0
        skos_gora_prawo = (wier - 1 > -1 and kol + 1 < 10 and wiersze[wier-1][kol+1] == "w") or ((i % 9 == 0)) or wier == 0
        skos_dol_lewo = (wier + 1 < 10 and kol - 1 > -1 and wiersze[wier+1][kol-1] == "w") or (i % 10 == 0) or wier == 9
        skos_dol_prawo = (wier + 1 < 10 and kol + 1 < 10 and wiersze[wier+1][kol+1] == "w") or (i % 9 == 0) or wier == 9
        if wiersze[wier + i][kol] != "w" and wyzej and nizej and lewo and prawo and skos_gora_lewo and skos_gora_prawo and skos_dol_lewo and skos_dol_prawo:
            return False
    return True

def spr_poz(wiersze,wier,kol,dl):
    for i in range(dl):
        wyzej = wier - 1 > -1 and wiersze[wier-1][kol + i] == "w"
        nizej = wier + 1 < 10 and wiersze[wier+1][kol + i] == "w"
        lewo = (i % 10 == 0) or (kol - 1 > -1 and wiersze[wier-10][kol + i] == "w")
        prawo = (i % 9 == 0) or (kol + 1 < 10 and wiersze[wier][kol+1] == "w")
        skos_gora_lewo = (wier - 1 > -1 and kol - 1 > -1 and wiersze[wier-1][kol-1] == "w") or (i % 10 == 0) or wier == 0
        skos_gora_prawo = (wier - 1 > -1 and kol + 1 < 10 and wiersze[wier-1][kol+1] == "w") or ((i % 9 == 0)) or wier == 0
        skos_dol_lewo = (wier + 1 < 10 and kol - 1 > -1 and wiersze[wier+1][kol-1] == "w") or (i % 10 == 0) or wier == 9
        skos_dol_prawo = (wier + 1 < 10 and kol + 1 < 10 and wiersze[wier+1][kol+1] == "w") or (i % 9 == 0) or wier == 9
        if wiersze[wier][kol + i] != "w" and wyzej and nizej and lewo and prawo and skos_gora_lewo and skos_gora_prawo and skos_dol_lewo and skos_dol_prawo:
            return False
    return True



def pionowo(dl,wiersze):
    lista = []
    for kolumna in range(10):
        for wier in range(10-dl):
            sprawdzanie = spr_pion(wiersze,wier,kolumna,dl)
            if sprawdzanie:
                lista.append(["pionowo",wier,kolumna])
    return lista

def poziomo(dl,wiersze):
    lista = []
    for wier in range(10):
        for kol in range(10-dl):
            sprawdzanie = spr_poz(wiersze,wier,kol,dl)
            if sprawdzanie:
                lista.append(["poziomo",wier,kol])
    return lista

def wypelnianie(wiersze,los,dl):
    if los[0] == "pionowo":
        if los[1] > 0 and los[2] < 10:
            wiersze[los[1]][los[2]] = "n"
        if los[1] > 0 and los[2]+1 < 10:
            wiersze[los[1]][los[2]+1] = "n"
        if los[1] > 0 and los[2]-1 > -1:
            wiersze[los[1]][los[2]-1] = "n"
        for i in range(dl):
            wiersze[los[1]+i][los[2]] = "z"
            if los[2]+1 < 10:
                wiersze[los[1]+i][los[2]] = "n"
            if los[2]-1 > -1:
                wiersze[los[1]+i][los[2]-1] = "n"
                
        if los[1]+dl + 1 < 10 and los[2] < 10:
            wiersze[los[1]+1+dl][los[2]] = "n"
        if los[1]+dl + 1 < 10 and los[2]+1 < 10:
            wiersze[los[1]+1+dl][los[2]+1] = "n"
        if los[1]+dl + 1 < 10 and los[2]-1 > -1:
            wiersze[los[1]+1 + dl][los[2]-1] = "n"
    else:
        
                
    return wiersze 

    

def dodanie_statka(dl,wiersze):
    losowanie = []
    losowanie.extend(pionowo(dl,wiersze))
    losowanie.extend(poziomo(dl,wiersze))
    los = random.choice(losowanie)
    wiersze = wypelnianie(wiersze,los,dl)
##    print(los,wiersze)
    return wiersze

def STATKI():
    speed(0)
    pensize(1.5)
    b = 40
    penup()
    bk(200)
    lt(90)
    bk(200)
    pendown()
    wiersz = ["w" for i in range(10)]
    wiersze = [copy.copy(wiersz)for i in range(10)]

    for i in range(4,0,-1):
        for j in range(i):
            wiersze = dodanie_statka(i,wiersze)
    
    

    print(wiersze)




tracer(0,0)
STATKI()
update()
print(":)")





























