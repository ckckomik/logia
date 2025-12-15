from turtle import *
from math import *

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def kolumna(b,ile,zwykly):
    for i in range(ile):
        if zwykly:
            if i % 2 == 0:
                fillcolor("bisque")
            else:
                fillcolor("lightskyblue")
        else:
            if i % 2 == 1:
                fillcolor("bisque")
            else:
                fillcolor("lightskyblue")
        begin_fill()
        kw(b)
        end_fill()
        fd(b)
    bk(b*ile)

def POSADZKA(s,w):
    speed(0)
    penup()
    lt(90)
    najw = 1
    kandydat = najw + 1
    
    for i in range(min(s,w) + 2):
        if s % kandydat == 0 and w % kandydat == 0:
            najw = kandydat
        kandydat += 1
    
    ile_szer = s // najw
    ile_wys = w // najw
    b = 600 / (max(ile_szer,ile_wys))
    bk(b * ile_wys / 2)
    rt(90)
    bk(b*ile_szer/2)
    lt(90)

    for i in range(ile_szer):
        if i % 2 == 0:
            jak = True
        else:
            jak = False
        kolumna(b,ile_wys,jak)
        rt(90)
        fd(b)
        lt(90)
        
    hideturtle()


tracer(0,0)
POSADZKA(700,70)
##POSADZKA(700,80)
##POSADZKA(150,250)
update()
