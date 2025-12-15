from math import *
from turtle import *
import random

def spr(pola,pole,dl):
    kierunki = ["p","l","g","d"]
    for m in range(4):
        kier = random.choice(kierunki)
        kierunki.pop(kierunki.index(kier))
        #czy wystarczy pol w ogole
        czy = False
        for p in range(dl):
            if kier == "p":
                if pole + p in [9,19,29,39,49,59,69,79,89,99] and p!=dl-1:
                    czy = True
                    break
            elif kier == "l":
                if pole - p in [0,10,20,30,40,50,60,70,80,90] and p!=dl-1:
                    czy = True
                    break
            elif kier == "g":
                if pole - 10 * p < 0:
                    czy = True
                    break
            else:
                if pole + 10 * p > 99:
                    czy = True
                    break
        if czy:
            continue
        for i in range(dl):
            if kier == "p":
                if pola[pole + i] != "w":
                    czy = True
                    break
            elif kier == "l":
                if pola[pole - i] != "w":
                    czy = True
                    break
            elif kier == "g":
                if pola[pole -i*10] != "w":
                    czy = True
                    break
            else:
                if pola[pole +i*10] != "w":
                    czy = True
                    break
        if czy != True:
            return kier
    return False

def zaznaczanie(plansza,kier,dl,pole):
    zielone = []
    for i in range(dl):
        if kier == "p":
            zielone.append(i+pole)
        elif kier == "l":
            zielone.append(pole-i)
        elif kier == "g":
            zielone.append(pole - i*10)
        else:
            zielone.append(pole + i * 10)
    lista = []
    for p in zielone:
        if p not in [9,19,29,39,49,59,69,79,89,99]:
            lista.append(p + 10 + 1)
            lista.append(p - 10 + 1)
            lista.append(p + 1)
        if p not in [0,10,20,30,40,50,60,70,80,90]:
            lista.append(p + 10 - 1)
            lista.append(p - 10 - 1)
            lista.append(p - 1)
        lista.append(p - 10)
        lista.append(p + 10)
    idxy = []
    for i in range(len(lista)):
        if (lista[i] > 99) or (lista[i] < 0):
            idxy.append(i)
    for idx in idxy[::-1]:
        lista.pop(idx)
    for i in lista:
        plansza[i] = "o"
    for i in zielone:
        plansza[i] = "z"
    return plansza

def kw(col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(40)
        rt(90)
    end_fill()

def STATKI():
    speed(0)
    penup()
    pensize(1.5)
    bk(200)
    lt(90)
    bk(200)
    pendown()
    plansza = ["w" for i in range(100)]
    dostepne = [i for i in range(100)]

    for dl in range(4,0,-1):
        nie_mozna = []
        for i in range(abs(4 - dl) + 1):
            while True:
                pole = random.choice(dostepne)
                if pole in nie_mozna:
                    continue
                kier_lub_czy_mozna = spr(plansza,pole,dl)
                if kier_lub_czy_mozna != False:
                    kier = kier_lub_czy_mozna
                    plansza = zaznaczanie(plansza,kier,dl,pole)
                    break
    for i in range(0,100,10):
        wiersz = plansza[i:i+10]
        for e in wiersz:
            if e == "z":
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



























