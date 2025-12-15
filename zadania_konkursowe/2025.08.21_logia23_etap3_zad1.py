from math import *

def sfeniczne():
    n = int(input())
    wynik = []
    temp = []
    statusy = [0] * (10_000 + 2)
    pierwsze = []
    najm1 = 10 ** 25
    najm2 = 10 ** 25
    najm3 = 10 ** 25

    for i in range(2,5000 + 1):
        if statusy[i] == 0:
            pierwsze.append(i)
            for j in range(i * 2,5001,i):
                statusy[j] = 1

    dl = len(pierwsze)
    
    for i in range(dl - 2):
        for j in range(i + 1,dl - 1):
            licznik = 0
            for k in range(j + 1,dl):
                iloczyn = pierwsze[i] * pierwsze[j] * pierwsze[k]
                if licznik >= 3:
                    break
                if iloczyn > n:
                    if iloczyn < najm1:
                        najm1 = iloczyn
                    elif iloczyn < najm2:
                        najm3 = min(najm2,najm3)
                        najm2 = iloczyn
                    elif iloczyn < najm3:
                        najm3 = iloczyn
                        
                    licznik += 1
                    
    return najm1,najm2,najm3
    

print(sfeniczne())













