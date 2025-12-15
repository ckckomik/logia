from math import *

def droga(trasa):
    wynik = 0
    n = len(trasa)
    wynik += trasa[0][1]

    for i in range(n - 1):
        if type(trasa[i]) == int:
            wynik += trasa[i + 1][1]
            continue
        else:
            wynik += trasa[i][0]
            
        if type(trasa[i + 1]) == list:
            roznica = abs(trasa[i][0] - trasa[i + 1][0]) 
            wynik += roznica
        else:
            wynik += trasa[i][1]
            wynik += trasa[i + 1]
            
    wynik += trasa[-1][0]
    wynik += trasa[-1][1]
    print(wynik)
            


droga([[40,20],[50,30],10,[20,20],20,[40,10]])
print()
droga([[10,10],[20,30]]) # moje
droga([[1,2],3,[4,5]])
















