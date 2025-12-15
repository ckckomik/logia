from turtle import *
from math import *

def nowy(alfabet,wiersz,krok):
    alfabet *= 103
    dl = len(wiersz)
    nowy_w = []
    for i in range(dl):
        idx = alfabet.index(wiersz[i])
        nowy_w.append(alfabet[idx + krok])
    return "".join(map(str,nowy_w))

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def MOZAIKA(kolory,klucz,wiersz):
    speed(0)
    krok = klucz
    alfabet = kolory
    liczba_wierszy = len(alfabet) + 1
    wiersze = []
    dl_wiersza = len(wiersz)
    b = 300 / liczba_wierszy 
    penup()
    bk(b*dl_wiersza/2)
    lt(90)
    bk(150)
    pendown()
    
    for i in range(liczba_wierszy):
        wiersze.append(wiersz)
        wiersz = nowy(alfabet,wiersz,krok)

    for i in range(liczba_wierszy):
        p = position()
        for j in range(dl_wiersza):
            if wiersze[i][j] == "x":
                fillcolor("black")
            elif wiersze[i][j] == "b":
                fillcolor("white")
            elif wiersze[i][j] == "f":
                fillcolor("purple")
            else:
                fillcolor("green")
            begin_fill()
            kw(b)
            end_fill()
            rt(90)
            fd(b)
            lt(90)
        penup()
        setposition(p)
        pendown()
        fd(b)
        
##    home()
    hideturtle()


tracer(0,0)
##MOZAIKA("xfzb",6,"xxxfffbbbxxx")
MOZAIKA ("bzx", 1, "bzxzb")
update()













