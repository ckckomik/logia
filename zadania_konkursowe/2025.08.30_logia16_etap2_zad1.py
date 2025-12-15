from turtle import *
from math import *

def tr():
    a = 40 
    rt(30)
    fd(a)
    rt(120)
    fd(a)
    rt(120)
    fd(a)
    rt(90)

def gw(col):
    p = position()
    h = heading()
    rt(60)
    fd(40)
    rt(150)
    for i in range(6):
        tr()
        rt(90)
        fd(40 / 2)
        lt(30)

    rt(90)
    fillcolor(col)
    begin_fill()
    for i in range(6):
        fd(40 / 2)
        rt(60)
    end_fill()
    
    penup()
    setposition(p)
    setheading(h)
    pendown()
    
def trzy(licznik,idx):
    if licznik[idx] == 0:
        gw("red")
    elif licznik[idx] == 1:
        gw("yellow")
    else:
        gw("darkblue")
    penup()
    rt(60)
    fd(60)
    lt(60)
    bk(40 / 2)
    pendown()
    idx += 1
    if licznik[idx] == 0:
        gw("red")
    elif licznik[idx] == 1:
        gw("yellow")
    else:
        gw("darkblue")
    penup()
    bk(40)
    rt(60)
    bk(40 / 2)
    lt(60)
    pendown()
    if licznik[idx] == 0:
        gw("red")
    elif licznik[idx] == 1:
        gw("yellow")
    else:
        gw("darkblue")
    rt(60)
    penup()
    fd(60)
    lt(60)
    bk(40 / 2)
    pendown()

def sze(liczba):
    speed(0)
    licznik = [0] * 10
    lt(90)

    for i in str(liczba):
        licznik[int(i)] += 1
        
    for idx in range(0,9,3):
        trzy(licznik,idx)
    hideturtle()
    

tracer(0,0)
sze(321458973)
update()







