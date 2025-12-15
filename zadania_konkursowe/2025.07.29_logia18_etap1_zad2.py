from turtle import *
from math import *

def cos(b):
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b*2)
    rt(90)
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b*4)
    rt(90)
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b)
    rt(90)
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b)
    rt(90)
    fd(b*2)
    lt(90)
    fd(b*2)
    lt(90)
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b)
    rt(90)
    fd(b)
    lt(90)
    fd(b)
    rt(90)
    fd(b)
    rt(90)

def zielone(b):
    fillcolor("green")
    begin_fill()
    cos(b)
    end_fill()

def zolte(b):
    h = heading()
    p = position()
    penup()
    rt(90)
    fd(b*4)
    lt(90)
    fd(b*4)
    rt(180)
    pendown()
    fillcolor("yellow")
    begin_fill()
    cos(b)
    end_fill()
    penup()
    setposition(p)
    setheading(h)
    pendown()

def rzad(b,ktore,ile):
    w = position()
    if ktore == 1:
        for i in range(ile):
            zielone(b)
            penup()
            fd(b*2.5)
            rt(90)
            fd(b*5.5)
            lt(90)
            pendown()
        penup()
        setposition(w)
        fd(b*5)
        pendown()
            
    else:
        for i in range(ile):
            zolte(b)
            penup()
            fd(b*2.5)
            rt(90)
            fd(b*5.5)
            lt(90)
        penup()
        setposition(w)
        fd(b*3)
        pendown()
            
def flaga(n):
    speed(0)
    pensize(1.5)
    b = 8 *2
    penup()
    bk(400)
    lt(90)
    bk(400)
    pendown()

    for i in range(n):
        if i%2 == 0:
            rzad(b,1,n - i)
        else:
            rzad(b,2,n - i)

    hideturtle()

tracer(0,0)
flaga(14)
update()
































