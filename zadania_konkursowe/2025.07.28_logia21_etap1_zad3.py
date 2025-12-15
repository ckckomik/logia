from turtle import *
from math import *

def kw(b):
    fillcolor("gold")
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def jedno(b):
    h = heading()
    p = position()
    lt(30)
    kw(b)
    rt(90)
    fd(b)
    rt(60)
    fd(b)
    lt(180)
    kw(b)
    fd(b)
    rt(90)
    fd(b)
    lt(60)
    kw(b)
    fd(b)
    rt(60)
    bk(b)
    lt(90)
    kw(b)
    penup()
    setposition(p)
    setheading(h)
    pendown()

def rzad(b,ile):
    q = position()
    x = heading()
    for i in range(int(ile)):
        jedno(b)
        penup() 
        rt(60)
        fd(b)
        rt(60)
        fd(b)
        lt(90)
        fd(b)
        rt(120)
        fd(b)
        lt(150)
        pendown()
    penup()
    setposition(q)
    setheading(x)
    pendown()

def posadzka(n):
    pensize(1.5)
    speed(0)
    b = 24 * 2
    penup()
    bk(250)
    lt(90)
    bk(300)
    pendown()

    for i in range(int(n/2)):
        rzad(b,n/2 + 1)
        lt(30)
        fd(b)   
        rt(30)
        penup()
        fd(b)
        pendown()
        rt(30)
        fd(b)
        lt(30)
    hideturtle()


tracer(0,0)
posadzka(14)
update()































