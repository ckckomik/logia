from math import *

def lustro(liczba,n):
    wynik=-1
    suma=0
    reverse=int(str(liczba)[::-1])   
    suma=liczba+reverse
    odwrot=int(str(suma)[::-1])
    if suma==odwrot:
        wynik=suma
    else:
        for i in range(n-1):
            suma+=odwrot
            odwrot=int(str(suma)[::-1])
            if suma==odwrot:
                wynik=suma
                break
    print(wynik)

lustro(125,3)































