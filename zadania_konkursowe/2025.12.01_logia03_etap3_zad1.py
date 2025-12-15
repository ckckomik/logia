from turtle import *
from math import *
import random

def kw(col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(40)
        rt(90)
    end_fill()

def sprawdzanie(pole,dostepne,dl):
    if pole not in dostepne:
        return False
    kierunki = ["r","l","u","d"]
    for k in range(4):
        kier = random.choice(kierunki)
        kierunki.pop(kierunki.index(kier))
        for i in range(dl):
            if kier == "r":
                if pole + i not in dostepne:
                    break
                if i != dl - 1 and pole + i in [9,19,29,39,49,59,69,79,89,99]:
                    break
                if i == dl-1:
                    return kier
            elif kier == "l":
                if pole - i not in dostepne:
                    break
                if i != dl - 1 and pole - i in [0,10,20,30,40,50,60,70,80,90]:
                    break
                if i == dl-1:
                    return kier
            elif kier == "u":
                if pole - i * 10 not in dostepne:
                    break
                if i == dl-1:
                    return kier
            else:
                if pole + i * 10 not in dostepne:
                    break
                if i == dl-1:
                    return kier
    return False

def sasiedzi(pole,dl,kier,dostepne):
    otaczajace = []
    idx = pole
    for i in range(dl):
        if idx not in [0,10,20,30,40,50,60,70,80,90]:
            if idx - 1 in dostepne:
                dostepne.pop(dostepne.index(idx-1))
            if idx - 1 + 10 in dostepne:
                dostepne.pop(dostepne.index(idx-1 + 10))
            if idx - 1 - 10 in dostepne:
                dostepne.pop(dostepne.index(idx-1 - 10))
        if idx not in [9,19,29,39,49,59,69,79,89,99]:
            if idx + 1 in dostepne:
                dostepne.pop(dostepne.index(idx+1))
            if idx + 1 + 10 in dostepne:
                dostepne.pop(dostepne.index(idx+1 + 10))
            if idx + 1 - 10 in dostepne:
                dostepne.pop(dostepne.index(idx+1 - 10))
        if idx - 10 in dostepne:
            dostepne.pop(dostepne.index(idx-10))
        if idx + 10 in dostepne:
            dostepne.pop(dostepne.index(idx+10))
        if kier == "r":
            idx += 1
        elif kier == "l":
            idx -= 1
        elif kier == "u":
            idx -= 10
        else:
            idx += 10   
    return dostepne


def STATKI():
    speed(0)
    pensize(1.5)
    penup()
    bk(200)
    lt(90)
    bk(200)
    pendown()
    zielone = []
    dostepne = [i for i in range(100)]

    for dl in range(4,0,-1):
        oznaczone_ze_nie_dziala_dla_tego_masztowca = []
        for i in range(abs(4 - dl) + 1):
            if dl == 1:
                print("HII")
            licznik = 0
            while licznik < 1:
                pole = random.choice(dostepne)
                if pole in oznaczone_ze_nie_dziala_dla_tego_masztowca:
                    continue
                if dl == 1:
                    if pole in dostepne and sprawdzanie(pole,dostepne,1) != False:
                        zielone.append(pole)
                        break
                if sprawdzanie(pole,dostepne,dl) != False:
                    kier = sprawdzanie(pole,dostepne,dl)
                    for j in range(dl):
                        if kier == "r":
                            zielone.append(pole + j)
                        elif kier == "l":
                            zielone.append(pole - j)
                        elif kier == "u":
                            zielone.append(pole - 10 * j)
                        else:
                            zielone.append(pole + 10 * j)
                    dostepne = sasiedzi(pole,dl,kier,dostepne)
                    licznik += 1
                    break
                else:
                    oznaczone_ze_nie_dziala_dla_tego_masztowca.append(pole)
    print(dostepne)
    print()
    print(zielone)

    for i in range(10):
        for j in range(10):
            if i * 10 + j in zielone:
                kw("green")
            else:
                kw("white")
            rt(90)
            fd(40)
            lt(90)
        rt(90)
        bk(400)
        lt(90)
        fd(40)
    hideturtle()


tracer(0,0)
STATKI()
update()























