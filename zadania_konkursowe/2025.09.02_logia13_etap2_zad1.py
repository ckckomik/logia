from math import *
from turtle import *

def cezar(kolory, krok, wiersz):
    alfabet = kolory * 150
    nowy_wiersz = []

    for i in range(len(wiersz)):
        numerek = alfabet.index(wiersz[i])
        nowy_wiersz.append(alfabet[numerek + krok])

    return nowy_wiersz

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def rysuj(wiersz, b):
    warszawa = position()
    for i in range(len(wiersz)):
        if wiersz[i] == "x":
            fillcolor("black")
        elif wiersz[i] == "c":
            fillcolor("red")
        elif wiersz[i] == "f":
            fillcolor("purple")
        elif wiersz[i] == "z":
            fillcolor("lime")
        elif wiersz[i] == "b":
            fillcolor("white")
        begin_fill()
        kw(b)
        rt(90)
        fd(b)
        lt(90)
        end_fill()
    penup()
    setposition(warszawa)
    pendown()

def MOZAIKA(kolory,klucz,wiersz):
    krok = klucz
    dl_wiersza = len(wiersz)
    liczba_wierszy = len(kolory) + 1
    rzedy = [list(wiersz)]
    b = 300 / liczba_wierszy
    penup()
    bk(300)
    lt(90)
    bk(150)
    pendown()
    
    for i in range(liczba_wierszy):
        wiersz = cezar(kolory,krok,wiersz)
        rzedy.append(wiersz)

    for i in range(liczba_wierszy):
        rysuj(rzedy[i],b)
        fd(b)
        
    hideturtle()
        

tracer(0,0)
MOZAIKA("xfzb",6,"xxxfffbbbxxx")
update()















