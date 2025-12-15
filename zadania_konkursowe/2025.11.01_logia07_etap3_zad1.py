from turtle import *
from math import *

def p(szer,wys):
    for i in range(2):
        fd(wys)
        rt(90)
        fd(szer)
        rt(90)

def kolumna(szer,wys,ile_zam,ile_narys):
    for i in range(ile_narys):
        if ile_zam > 0:
            fillcolor("gray")
            begin_fill()
            p(szer,wys)
            end_fill()
        else:
            p(szer,wys)
        ile_zam -= 1
        fd(wys)
    bk(ile_narys * wys)




def WYKS(wyraz):
    if len(wyraz) == 0:
        return
    speed(0)
    penup()
    bk(200)
    lt(90)
    bk(200)
    pendown()
    najdalsza = ord(max(list(wyraz))) - 96

    szer = 400 / (najdalsza)
    dzielnik = 1
    for lit in range(26):
        dzielnik = max(dzielnik,wyraz.count(chr(97 + lit)))
    wys = 400 / dzielnik

    for i in range(najdalsza):
        kolumna(szer,wys,wyraz.count(chr(97 + i)),dzielnik)
        rt(90)
        fd(szer)
        lt(90)
    hideturtle()


tracer(0,0)
##WYKS("alabama")
##WYKS("baba")
WYKS("celnik")
update()





















