from math import *
from turtle import *

def tr1(b,c):
    fd(b)
    rt(90)
    fd(b)
    rt(135)
    fd(c)
    rt(135)

def tr2(b,c):
    fd(c)
    rt(135)
    fd(b)
    rt(90)
    fd(b)
    rt(135)

def zak_cz(b,c,jaki):
    fillcolor("black")
    begin_fill()
    if jaki == 1:
        tr1(b,c)
    else:
        tr2(b,c)
    end_fill()
    
def domek(b,c,numer):
    rt(90)
    fd(b)
    lt(90)
    fd(b)
    for i in range(1,9):
        if numer == str(i):
            if i % 2 == 1:
                zak_cz(b,c,1)
            else:
                zak_cz(b,c,2)
        else:
            if i % 2 == 1:
                tr1(b,c)
            else:
                tr2(b,c)
        rt(45)
    fd(b)
    lt(90)
    bk(b)
    if numer == "9":
        zak_cz(b,c,1)
    else:
        tr1(b,c)
    fd(b*2)
    rt(135)
    if numer in "02468":
        fillcolor("gray")
        begin_fill()
        tr2(b,c)
        end_fill()
    else:
        tr2(b,c)
    lt(45)
    bk(b*2)

def DOMKI(liczba):
    speed(0)
    liczba = str(liczba)
    b = 600 / (2 * len(liczba))
    c = sqrt((b**2)*2)
    penup()
    bk(300)
    lt(90)
    pendown()

    for i in range(len(liczba)):
        domek(b,c,liczba[i])
        rt(90)
        fd(b*2)
        lt(90)

    hideturtle()


tracer(0,0)
##DOMKI(1000)
##DOMKI(4545)
DOMKI(2468)
update()



















