from math import *
from turtle import *

def czw(col,wysokosc,szerokosc):
    fillcolor(col)
    begin_fill()
    for i in range(2):
        fd(wysokosc)
        rt(90)
        fd(szerokosc)
        rt(90)
    end_fill()

def part(n,wys,szer,parter):
    dl = len(parter)
    a = szer / (dl ** 2 + dl + 1)
    b = a * n
    wys_parteru = wys / n
    if b > (wys_parteru) / 3 :
        b = (wys_parteru) / 3
        a = (szer - n * b) / (n+1)
    drzwi_zam = ["g","j","p","q"]
    drzwi_otw = ["y"]
    okna_otw = ["a","e","i","o","u","y"]
    czw("light gray",wys_parteru,szer)
    print(a,b)
    for i in parter:
        rt(90)
        fd(a)
        lt(90)
        if i in drzwi_zam:
            czw("brown",2*b,b)
        elif i in drzwi_otw:
            czw("yellow",2*b,b)
        elif i in okna_otw:
            fd((wys_parteru - b )/ 2)
            czw("yellow",b,b)
            bk((wys_parteru - b )/ 2)
        else:
            fd((wys_parteru - b )/ 2)
            czw("brown",b,b)
            bk((wys_parteru - b )/ 2)


def DOM(a,h,kod):
    penup()
    speed(0)
    bk(a / 2)
    lt(90)
    bk(h / 2)
    n = len(kod)

    part(n,a,h,kod[0])







tracer(0,0)
DOM(90,86,["jan","lubi","lot"])
update()





































