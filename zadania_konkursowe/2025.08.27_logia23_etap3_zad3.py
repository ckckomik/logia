from math import *

def arkusz():
    wejscie = ["A1:C2","A2:F2","B2:F2","E1:F4"]
    bylismy = [False] * (26 + 26 * 26)
    wiersz = []
    temp = []

    for i in range(len(wejscie)):
        zakres = wejscie[i]
        element = ""
        for j in range(len(zakres)):
            if (ord(zakres[j]) >= ord("A") and ord(zakres[j]) <= ord("Z")) or zakres[j] in "123456789":
                element += zakres[j]
        temp.append(element)

    



    print(temp)  

    for i in range(26):
        wiersz.append(chr(i + 65))

    for i in range(26):
        for j in range(26):
            wiersz.append(chr(i + 65) + chr(j + 65))

    











arkusz()
























