from math import *

def rekurencja(n,plansza,poprz,idx,trasa = ""):
    idx = int(idx)
    if plansza[idx] == "M":
        return trasa
    
    nie_skr_gora = idx - n >= 0
    nie_skr_dol = idx + n < n * n
    nie_skr_lewo = idx % n != 0
    nie_skr_prawo = (idx + 1) % n != 0
    
    if nie_skr_gora and plansza[int(idx - n)] != "X" and idx - n != poprz:
        if rekurencja(n,plansza,idx,idx - n,trasa + "G") != "BRAK":
            return rekurencja(n,plansza,idx,idx - n,trasa + "G") 
    if nie_skr_dol and plansza[int(idx + n)] != "X" and idx + n != poprz:
        if rekurencja(n,plansza,idx,idx + n,trasa + "D") != "BRAK":
            return rekurencja(n,plansza,idx,idx + n,trasa + "D") 
    if nie_skr_lewo and plansza[int(idx - 1)] != "X" and idx - 1 != poprz:
        if rekurencja(n,plansza,idx,idx - 1,trasa + "L") != "BRAK":
            return rekurencja(n,plansza,idx,idx - 1,trasa + "L") 
    if nie_skr_prawo and plansza[int(idx + 1)] != "X" and idx + 1 != poprz:
        if rekurencja(n,plansza,idx,idx + 1,trasa + "P") != "BRAK":
            return rekurencja(n,plansza,idx,idx + 1,trasa + "P")
    return "BRAK"

def gra():
    plansza = input()
    dl = len(plansza)
    n = sqrt(dl)
    idx = plansza.index("J")
    m = ""
    j = ""

    if rekurencja(n,plansza,None,idx) != "BRAK":
        trasa = rekurencja(n,plansza,None,idx)
        idx_m = len(trasa) - 1
        idx_j = 0
        while idx_m >= idx_j:
            if trasa[idx_m] == "G":
                m += "D"
            elif trasa[idx_m] == "D":
                m += "G"
            elif trasa[idx_m] == "L":
                m += "P"
            elif trasa[idx_m] == "P":
                m += "L"
            idx_m -= 1
            if idx_m < idx_j:
                break
            j += trasa[idx_j]
            idx_j += 1
        return m + "\n" + j
    else:
        return "BRAK"


print(gra())






































