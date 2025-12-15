from math import *

def MAXX(slowo):
    secik = list(set(slowo))
    dl = len(secik)
    n = len(slowo)
    najdl = 0
    przedzial = [0,0]

    for i in range(dl):
        litera = secik[i]
        liczba = 0
        takie_same = []
        for j in range(n):
            if slowo[j] == litera:
                takie_same.append(j)

        najm = min(takie_same)
        najw = max(takie_same)
        roznica = abs(najw - najm)
        if roznica > najdl:
            przedzial[0] = najm
            przedzial[1] = najw
            najdl = roznica

    return slowo[przedzial[0] : przedzial[1] +1]
    

print(MAXX("bbbaaubueytwyetrywax"))
print(MAXX("abcdefghij"))












