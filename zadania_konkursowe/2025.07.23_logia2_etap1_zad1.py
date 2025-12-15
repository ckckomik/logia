from turtle import *
from math import *

def sz(col,dl):
    fillcolor(col)
    begin_fill()
    lt(60)
    for i in range(6):
        fd(dl)
        rt(60)
    rt(60)
    end_fill()

def jedno(a,b):
    h = heading()
    p = position()
    sz("gold",b)
    lt(60)
    fd(b/2)
    rt(90)
    sz("darkorange",a)
    penup()
    setheading(h)
    setposition(p)
    pendown()

def rzad(a,b,n):
    p = position()
    h = heading()
    for i in range(n):
        jedno(a,b)
        penup()
        rt(60)
        fd(b)
        rt(60)
        fd(b)
        lt(120)
        pendown()
    penup()
    setposition(p)
    setheading(h)
    pendown()




def motyw():
    speed(0)
    b = 480/(3 * 2 + 2)
    a = sin(radians(60)) * b
    penup()
    lt(90)
    bk(240)
    pendown()

    rzad(a,b,1)
    penup()
    lt(60)
    fd(b * 3)
    rt(60)
    pendown()
    rzad(a,b,4)
    rt(60)
    fd(b)
    lt(60)
    fd(b)
    rzad(a,b,3)
    lt(60)
    fd(b)
    rt(60)
    fd(b)
    rzad(a,b,4)
    penup()
    rt(60)
    fd(b * 3)
    lt(60)
    pendown()
    rzad(a,b,1)
    home()
##    hiderturtle()


tracer(0,0)
motyw()
update()


























 
