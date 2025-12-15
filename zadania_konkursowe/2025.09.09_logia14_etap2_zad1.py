from math import *
from turtle import *

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def zak(b):
    fillcolor("lime")
    begin_fill()
    kw(b)
    end_fill()

def rzad(b,dl,ile_zak):
    for i in range(dl):
        if i < ile_zak:
            zak(b)
        else:
            kw(b)
        fd(b)
    bk(b * dl)
        
def litera(b,literka):
    p = position()
    ile_zost = ord(literka) - 97
    for i in range(4):
        if ile_zost > 4:
            rzad(b,4,4)
            ile_zost -= 4
        else:
            rzad(b,4,ile_zost)
            ile_zost = 0
        fd(b * 5)
        rt(90)
    lt(90)
    bk(b)
    rt(90)
    fd(b)
    if ile_zost > 3:
        rzad(b,3,3)
        ile_zost -= 3
    else:
        rzad(b,3,ile_zost)
        ile_zost = 0
    fd(b * 3)
    rt(90)
    fd(b)
    for i in range(2):
        if ile_zost > 2:
            rzad(b,2,2)
            ile_zost -= 2
        else:
            rzad(b,2,ile_zost)
            ile_zost = 0
        fd(b * 2)
        rt(90)
        fd(b)
    fd(b)
    rt(90)
    rzad(b,2,ile_zost)
    penup()
    setposition(p)
    pendown()
    
def kolumna(a,b,n,literka,pietro):
    for i in range(n):
        kw(a)
        fd(a)
    bk(n * a)
    fd(pietro * a)
    litera(b,literka)
    bk(pietro * a)


def szyfruj(slowo,n):
    speed(0)
    a = 760 / len(slowo)
    b = a / 5
    penup()
    bk(760 / 2)
    lt(90)
    bk(a * n / 2)
    pendown()
    licznik = n - 1
    w_dol = True

    for i in range(len(slowo)):
        kolumna(a,b,n,slowo[i],licznik)
        rt(90)
        fd(a)
        lt(90)
        if w_dol:
            if licznik == 0:
                w_dol = False
                licznik += 1
            else:
                licznik -= 1
        else:
            if licznik == n - 1:
                w_dol = True
                licznik -= 1
            else:
                licznik += 1
    home()
##    hideturtle()
            


tracer(0,0)
szyfruj("dokumentygoogle",5)
##szyfruj("programowanie",3)
update()














