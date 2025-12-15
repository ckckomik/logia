from math import *

def wagi_napisow():
    napisy = input().split()
    wynik = []
    wagi = [0] * len(napisy)

    for i in range(len(napisy)):
        wyraz = napisy[i]
        
        if len(wyraz) %2 == 0:
            for j in range(int(len(wyraz)/2)):
                wagi[i] += j+1   
        else:
            for j in range(int(len(wyraz)/2+1)):
                wagi[i] += j+1

        for j in range(int(len(wyraz)/2)):
            wagi[i] += j+1

        for m in range(len(wyraz)):
            if wyraz[m] in "aeiouy":
                wagi[i] -= 1
            else:
                wagi[i] += 1

    for i in range(len(napisy)):
        najm = 99999999
        for j in range(len(napisy)):
            if wagi[j] < najm:
                najm = wagi[j]
                idx = j

        wynik.append(napisy[idx])
        wagi.pop(idx)
        napisy.pop(idx)

    return wynik


print(*wagi_napisow())




































