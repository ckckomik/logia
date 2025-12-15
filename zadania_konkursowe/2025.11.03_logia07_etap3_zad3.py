from math import *
import copy

def mozna(zakres,dl):
    for a in range(len(zakres)):
        for b in range(len(zakres)):
            if a == b:
                continue
            if zakres[a] + zakres[b] <= dl or zakres[a] + dl <= zakres[b] or zakres[b] + dl <= zakres[a] or zakres[a] + zakres[b] <= dl:
                return False
    return True

def rekurencja(liczby,zakres = []):
    kandydat1 = 0
    if len(liczby) == 0:
        if len(zakres) < 3:
            return 0
        return len(zakres)
    
    if len(zakres) < 2 or (len(zakres) >= 2 and mozna(zakres,liczby[0])):
        kopia = copy.copy(zakres)
        kopia.append(liczby[0])
        kandydat1 = rekurencja(liczby[1:len(liczby)],kopia)
        
    kandydat2 = rekurencja(liczby[1:len(liczby)],zakres)
    return max(kandydat1,kandydat2)

def ILEMAX(liczby):
    return rekurencja(liczby,[])


print(ILEMAX([1,1,3]))
print(ILEMAX([2,789,5,3,3237,4]))



























