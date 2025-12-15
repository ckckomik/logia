from math import *

def MECZ(wyniki,n):
    Alek = []
    Olek = []

    for i in range(0,len(wyniki),2*n):
        suma_Alka = 0
        suma_Olka = 0
        for a in range(i,i+n):
            suma_Alka += int(wyniki[a])
        for o in range(i+n,i + n*2):
            suma_Olka += int(wyniki[o])
        if suma_Alka > suma_Olka:
            Alek.append(1)
            Olek.append(0)
        elif suma_Olka > suma_Alka:
            Olek.append(1)
            Alek.append(0)
        else:
            Alek.append(0)
            Olek.append(0)

    suma1 = sum(Alek)
    suma2 = sum(Olek)
    
    if suma1 > suma2:
        print("Alek")
    elif suma2 > suma1:
        print("Olek")
    else:
        print("Remis")


MECZ("1231",1)
MECZ("213345325166",2)








































