from math import *

def KK(gra):
    liczbax = gra[0].count("x")
    liczbao = gra[0].count("o")
    liczbaw = gra[0].count("w")
    if len(gra) == 1:
        if abs(liczbax - liczbao) <= 1:
            return "prawda"
        return "fałsz"
    if abs(liczbax - liczbao) > 1:
        return "fałsz"
    if liczbax == liczbao:
        nast = "niewiadomo"
    else:
        if liczbax > liczbao:
            nast = "o"
        else:
            nast = "x"
        
    for t in range(1,len(gra)):
        teraz = gra[t]
        zeszla = gra[t-1]
        idx = 0
        zmiany = 0
        for pole_teraz in teraz:
            pole_zeszle = gra[t-1][idx]
            if pole_zeszle != "w" and pole_teraz != pole_zeszle:
                return "fałsz"
            if pole_zeszle == "w" and pole_teraz != "w":
                zmiany += 1
                if zmiany >= 2:
                    return "fałsz"
                if pole_teraz == nast or nast == "niewiadomo":
                    if nast == "x":
                        nast = "o"
                    else:
                        nast = "x"
            idx += 1
        if zmiany == 0:
            return "fałsz"
    return "prawda"



print(KK(["xwxoxooww"]))
print(KK(["xwxoxooww","xwxoxooxw","xwxoxooxo"]))
print(KK(["wwxoxooww","xwxoxooxw"]))
print(KK(["wwwwwwwww","wwwwxwwww","owwwxwwww","oxwwxwwww"]))
































