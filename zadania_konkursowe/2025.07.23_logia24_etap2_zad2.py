from math import *

def kolorowy_zegar(g,m):
    kol_godz = dict()
    kol_min = dict()
    minuta = m
    godzina = g
    ktory = 0
    wynik = 0
    
    for i in range(60):
        if ktory == 0:
            kol_min[i] = "z"
            ktory += 1
            
        elif ktory == 1:
            kol_min[i] = "n"
            ktory += 1
            
        elif ktory == 2:
                kol_min[i] = "f"
                ktory += 1
                
        elif ktory == 3:
            kol_min[i] = "c"
            ktory += 1
            
        else:
            kol_min[i] = "p"
            ktory = 0

    for i in range(24):
        if i==0 or i==4 or i==8 or i==12 or i==16 or i==20:
            kol_godz[i] = "c"
        if i==1 or i==5 or i==9 or i==13 or i==17 or i==21:
            kol_godz[i] = "z"
        if i==2 or i==6 or i==10 or i==14 or i==18 or i==22:
            kol_godz[i] = "n"
        if i==3 or i==7 or i==11 or i==15 or i==19 or i==23:
            kol_godz[i] = "f"

    while True:
        if minuta != 0 and godzina != 0:
            if kol_min[minuta-1] == kol_godz[godzina-1]:
                break
        elif minuta != 0 and godzina ==0:
            if kol_min[minuta-1] == kol_godz[godzina]:
                break
        else:
            if kol_min[minuta] == kol_godz[godzina]:
                break
            
        if minuta == 59:
            minuta = 0
            if godzina == 23:
                godzina = 0
            else:
                godzina += 1
        else:
            minuta += 1

        wynik += 1

    return wynik

print(kolorowy_zegar(6,33))
print(kolorowy_zegar(7,36))
print(kolorowy_zegar(22,58))
































