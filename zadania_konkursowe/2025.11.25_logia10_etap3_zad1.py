from turtle import *
from math import *
import random
import copy

def strony(los,dostepne,pola,dl):
    kierunki = ["p","l","g","d"]
    for i in range(4):
        kier = random.choice(kierunki)
        kierunki.pop(kierunki.index(kier))
        zajete = []
        for j in range(dl):
            if kier == "p":
                if j != dl-1 and los + j in [9,19,29,39,49,59,69,79,89,99]:
                    break # bo skr prawy i nie wystarczy pol
                if los + j > 99 or pola[los + j] != "w":
                    break
                zajete.append(los + j)
            elif kier == "l":
                if j != dl-1 and los - j in [0,10,20,30,40,50,60,70,80,90]:
                    break
                if los - j < 0 or pola[los - j] != "w":
                    break
                zajete.append(los - j)
            elif kier == "g":
                if j != dl-1 and los - j * 10 < 0:
                    break
                if los - j * 10 < 0 or pola[los - j*10] != "w":
                    break
                zajete.append(los - j*10)
            else:
                if los + j * 10 > 99 or j != dl-1 and los + j * 10 > 99:
                    break
                if pola[los + j*10] != "w":
                    break
                zajete.append(los + j*10)
        if len(zajete) == dl:
            return zajete
    return False

def otaczajace(zajete):
    lista = []
    for pole in zajete:
        if pole not in [0,10,20,30,40,50,60,70,80,90]: #mozna dodac lewe
            lista.append(pole - 1)
            lista.append(pole - 1 - 10)
            lista.append(pole - 1 + 10)
        if pole not in [9,19,29,39,49,59,69,79,89,99]: #mozna dodac prawe
            lista.append(pole + 1)
            lista.append(pole + 1 - 10)
            lista.append(pole + 1 + 10)
        lista.append(pole + 10)
        lista.append(pole - 10)
    lista = list(set(lista))
    idxy_do_usuniecia = []
    for i in lista:
        if i < 0 or i > 99 or i in zajete:
            idxy_do_usuniecia.append(lista.index(i))
    idxy_do_usuniecia = sorted(idxy_do_usuniecia)[::-1]
    for idx in idxy_do_usuniecia:
        lista.pop(idx)
    return sorted(lista)

def kw(col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(40)
        rt(90)
    end_fill()

def rzad(wiersz):
    p = position()
    for i in wiersz:
        if i == "z":
            kw("green")
        else:
            kw("white")
        rt(90)
        fd(40)
        lt(90)
    penup()
    setposition(p)
    pendown()

def STATKI():
    speed(0)
    pensize(1.5)
    penup()
    bk(200)
    lt(90)
    bk(200)
    pendown()

    dostepne = [i for i in range(100)]
    pola = ["w" for i in range(100)]
    
    for dl in range(4,0,-1):
        for i in range(abs(dl - 4) + 1):
            temp = [] # tu dodajemy by nie wpasc w p. nieskonczoną
            while True:
                los = random.choice(dostepne)
                if los in temp: # by nie wpasc w nieskonczonosc prawie
                    continue
                if strony(los,dostepne,pola,dl) == False:
                    temp.append(los)
                    continue
                else:
                    zajete = strony(los,dostepne,pola,dl)
                    otacz = otaczajace(zajete)
                    for i in otacz:
                        pola[i] = "o"
                    for i in zajete:
                        pola[i] = "z"
                    break
    for w in range(0,100,10):
        rzad(pola[w:w + 10])
        fd(40)
    hideturtle()

tracer(0,0)
STATKI()
update()















