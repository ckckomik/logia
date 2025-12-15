from math import *
from turtle import *

def kw(col,b):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def rzad(b,col,ile):
    p = position()
    for i in range(ile):
        kw(col,b)
        rt(90)
        fd(b)
        lt(90)
    penup()
    setposition(p)
    pendown()

def oczko(b,col):
    penup()
    fillcolor("white")
    begin_fill()
    for i in range(4):
        for j in range(3):
            fd(b)
            lt(90)
            fd(b)
            rt(90)
        fd(b)
        rt(90)
    end_fill()
    penup()
    fd(b * 2)
    for i in range(4):
        kw(col,b)
        fd(b * 2)
        rt(90)
        bk(b)
    bk(b*2)
    pendown()

def skrajny(b,col):
    p = position()
    for i in range(44):
        rzad(b,col,11)
        penup()
        fd(b)
    bk(b * 43)
    rt(90)
    fd(b*5)
    lt(90)
    for i in range(6):
        oczko(b,col)
        penup()
        fd(b*7)
    penup()
    setposition(p)

def rownoleglobok(b):
    p = position()
    pencolor("olive")
    col = "olive"
    for i in range(8):
        rzad(b,col,8)
        fd(b)
        rt(90)
        fd(b)
        lt(90)
    penup()
    setposition(p)
    pencolor("black")
    pendown()

def rownoleglobok2(b):
    p = position()
    pencolor("olive")
    col = "olive"
    for i in range(8):
        rzad(b,col,8)
        fd(b)
        lt(90)
        fd(b)
        rt(90)
    lt(90)
    pencolor("black")
    bk(b)
    rt(90)
    penup()
    setposition(p)
    pendown()

def strzalka(b):
    w = position()
    rownoleglobok(b)
    penup()
    rt(90)
    fd(b*8)
    rownoleglobok2(b)
    penup()
    bk(b*8)
    lt(90)
    pendown()
    
def dywan():
    speed(0)
    b = 15
    penup()
    bk(990/2)
    lt(90)
    bk(330)
    pendown()
    skrajny(b,"black")
    rt(90)
    fd(b*11)
    lt(90)
    pendown()
    for i in range(44):
        rzad(b,"white",44)
        fd(b)
    bk(b*44)
    fd(b*12)
    rt(90)
    fd(b*4)
    lt(90)

    for i in range(4):
        strzalka(b)
        penup()
        fd(b*28)
        rt(90)
        fd(b* 8)
        pendown()
    penup()
    rt(90)
    fd(b*40)
    lt(90)
    bk(b*12)
    skrajny(b,"olive")
    home()
    hideturtle()
    


tracer(0,0)
dywan()
update()























