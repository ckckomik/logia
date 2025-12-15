from math import *

def furtka_Zosi():
    input()
    plot = list(map(int,input().split()))
    wynik = sum(plot)
    najw = 0
    drugi_najw = 0

    for i in range(len(plot)):
        if plot[i] > najw:
            najw = plot[i]
            idx = i

    wynik -= najw

    for i in range(len(plot)):
        roznica = idx - i
        if roznica <= 1 or idx == len(plot)-1 and i == 0:
            continue
        
        drugi_najw = max(drugi_najw,plot[i])
            
    wynik -= drugi_najw
    return wynik


print(furtka_Zosi())






























