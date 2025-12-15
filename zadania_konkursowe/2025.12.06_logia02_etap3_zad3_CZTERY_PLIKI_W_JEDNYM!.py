from math import *
from turtle import *

def dwojkowanie(n):
    wynik = ""
    if n == 0:
        return "0"
    while n > 0:
        wynik = str(n % 2) + wynik
        n //= 2
    return wynik

def DŁMP(kd):
    maxi = 0
    zapis = dwojkowanie(kd)
    dl = 0
    for i in zapis:
        if i == "1":
            dl += 1
        else:
            maxi = max(maxi,dl)
            dl = 0
    maxi = max(dl,maxi)
    print(maxi)


##DŁMP(31)
##DŁMP(128239)
##DŁMP(219)

def dziesietnienie(dwojkowy):
    wynik = 0
    potega = 0
    for i in dwojkowy[::-1]:
        wynik += (2 ** potega) * int(i)
        potega += 1
    return wynik

def PLOMBA(kd):
    najdl = 0
    ustawienie = dwojkowanie(kd)
    dl_ust = len(ustawienie)
    wynik = kd

    for i in range(dl_ust-1,-1,-1):
        if ustawienie[i] == "0":
            uklad = ustawienie[0:i] + "1" + ustawienie[i+1:]
            dl = 0
            maxi = 0
            for i in uklad:
                if i == "1":
                    dl += 1
                else:
                    maxi = max(maxi,dl)
                    dl = 0
            maxi = max(dl,maxi)
            kandydat = dziesietnienie(uklad)
            if maxi > najdl:
                najdl = maxi
                wynik = kandydat
                
    uklad = ustawienie + "1"
    dl = 0
    maxi = 0
    for i in uklad:
        if i == "1":
            dl += 1
        else:
            maxi = max(maxi,dl)
            dl = 0
    maxi = max(dl,maxi)
    kandydat = dziesietnienie(uklad)
    if maxi > najdl:
        najdl = maxi
        wynik = kandydat
    uklad = "1" + ustawienie 
    dl = 0
    maxi = 0
    for i in uklad:
        if i == "1":
            dl += 1
        else:
            maxi = max(maxi,dl)
            dl = 0
    maxi = max(dl,maxi)
    kandydat = dziesietnienie(uklad)
    if maxi > najdl:
        najdl = maxi
        wynik = kandydat
    print(wynik)


##PLOMBA(31)
##PLOMBA(128239)
##PLOMBA(219)

def KL(kd):
    wynik = []
    dwojkowy = dwojkowanie(kd)

    for i in range(len(dwojkowy)):
        if i == 0:
            if dwojkowy[i] == "0":
                rodzaj = "uj"
                wynik.append(-1)
            else:
                rodzaj = "dod"
                wynik.append(1)
        else:
            if dwojkowy[i] == "0" and rodzaj == "dod":
                rodzaj = "uj"
                wynik.append(-1)
            elif dwojkowy[i] == "1" and rodzaj == "uj":
                rodzaj = "dod"
                wynik.append(1)
            elif dwojkowy[i] == "1":
                wynik[-1] += 1
            else:
                wynik[-1] -= 1
    print(wynik)


##KL(31)
##KL(128239)
##KL(219)

def pionek(b):
    fillcolor("black")
    begin_fill()
    rt(90)
    fd(b/4)
    lt(60)
    for i in range(3):
        fd(b/2)
        rt(120)
    lt(30)
    end_fill()
    rt(30)
    fd((b/2) * 0.67)
    lt(30)
    begin_fill()
    for i in range(2):
        fd(b/4)
        rt(90)
        fd(b/6.5)
        rt(90)
    end_fill()
    fd(b/4.5)
    rt(90)
    fd(b/6.5 /2)
    lt(90)
    fillcolor("black")
    begin_fill()
    rt(90)
    circle(b / 6)
    lt(90)
    end_fill()

def kw(b,czy):
    pensize(1.5)
    for i in range(4):
        fd(b)
        rt(90)
    p = position()
    if czy:
        pionek(b)
        pensize(1.5)
    penup()
    setposition(p)
    pendown()


def RYSDR(dr):
    pensize(1.5)
    b = 750 / (len(str(dr))+2)
    speed(0)
    dr = str(dr)
    penup()
    bk(750/2)
    lt(90)
    bk(b/2)
    pendown()
    kw(b,False)
    rt(90)
    fd(b)
    lt(90)
    for i in dr:
        if i == "1":
            kw(b,True)
        else:
            kw(b,False)
        rt(90)
        fd(b)
        lt(90)
    kw(b,False)
    rt(90)
    fd(b)
    lt(90)
    hideturtle()


tracer(0,0)
##RYSDR(11111)
RYSDR(11111010011101111)
##RYSDR(11011011)
update()





















