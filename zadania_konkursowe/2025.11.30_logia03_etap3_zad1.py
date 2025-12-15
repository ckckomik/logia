from math import *
from turtle import *
import random
colormode(255)

def gw(dl,ile):
    pendown()
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    pencolor(r,g,b)
    begin_fill()
    kat = 360 / ile
    for i in range(ile):
        fd(dl)
        bk(dl)
        rt(kat)

def rekurencja(kod,dl):
    if type(kod) == int:
        ile = kod
        gw(dl,ile)
    else:
        ile = len(kod)
        for k in kod:
            penup()
            fd(dl*2)
            pendown()
            rekurencja(k,dl * 1/3)
            penup()
            bk(dl*2)
            rt(360 / len(kod))
            pendown()
        gw(dl,ile)

def GWIAZDY(kod):
    speed(0)
    penup()
    lt(90)
    pendown()
    dl = random.randint(20,80)
    rekurencja(kod,dl)
    hideturtle()
    

tracer(0,0)
GWIAZDY([12,6,6,[77,5,5,5,5,[3,3,3,3,3],4,4,4],24])
update()






