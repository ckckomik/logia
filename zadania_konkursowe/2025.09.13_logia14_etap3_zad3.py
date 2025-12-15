from math import *

def przesun(polecenie,poz):
    if polecenie == "g":
        poz[0] += 1
    elif polecenie == "p":
        poz[1] += 1
    elif polecenie == "d":
        poz[0] -= 1
    else:
        poz[1] -= 1
    return poz

def spotkanie(trasa1,trasa2):
    wynik = 0
    dl1 = len(trasa1)
    dl2 = len(trasa2)
    wiersze = [[]for i in range(400)]
    licznik = 1

    for i in range(400):
        for j in range(400):
            wiersze[i].append(licznik + j)
        licznik += 400

    poz1 = [199,199] #pierwsze wiersze, moja nowa zasada
    poz2 = [199,199]

    for i in range(100):
        if i != 0 and poz1 == poz2:
            return i
        idx1 = i % dl1
        idx2 = i % dl2
        polecenie1 = trasa1[idx1]
        polecenie2 = trasa2[idx2]
        poz1 = przesun(polecenie1,poz1)
        poz2 = przesun(polecenie2,poz2)

    return 0


print(spotkanie("pd","g"))
print(spotkanie("gp","pg"))
print(spotkanie("dg","ggppddll"))













