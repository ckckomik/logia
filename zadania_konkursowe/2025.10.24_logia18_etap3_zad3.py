from math import *
import copy

def strony(n,kolejnosc):
    wyniki = []
    stronki = []
    for i in range(len(kolejnosc)):
        for j in range(len(kolejnosc[i])):
            if kolejnosc[i][j] not in stronki:
                stronki.append(kolejnosc[i][j])
    stronki = sorted(stronki)
    ograniczenia = [[0,n-1]for i in range(n)]
    for i in range(len(kolejnosc)):
        uklad = kolejnosc[i]
        ograniczenia[stronki.index(uklad[0])][1] -= 1
        ograniczenia[stronki.index(uklad[1])][0] += 1

    def rekurencja(stronki,ograniczenia,zostaly,idx,ulozenie):
        if len(zostaly) == 1:
            if idx >= ograniczenia[stronki.index(zostaly[0])][0] and idx <= ograniczenia[stronki.index(zostaly[0])][1]:
                wyniki.append(ulozenie + zostaly[0])
        for i in range(len(zostaly)):
            literka = zostaly[i]
            if idx >= ograniczenia[stronki.index(zostaly[i])][0] and idx <= ograniczenia[stronki.index(zostaly[i])][1]:
                temp = zostaly[0:i] + zostaly[i + 1:len(zostaly)]
                rekurencja(stronki,ograniczenia,temp,idx + 1,ulozenie + literka)

    rekurencja(stronki.copy(),ograniczenia,stronki.copy(),0,"")
    print(len(wyniki))


strony(2,["ba"])
strony(4,["ab","ac","ad","db"])

































