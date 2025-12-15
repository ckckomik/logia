from turtle import *
from math import *

def wzor(dl):
    lt(30)
    for i in range(6):
        fd(dl)
        lt(60)
        fd(dl)
        rt(120)
    rt(30)

def g048(b):
    fillcolor("green")
    begin_fill()
    wzor(b)
    end_fill()

def g159(b):
    o=position()
    g048(b)
    penup()
    lt(30)
    fd(b)
    rt(120)
    fd(b/2)
    lt(90)
    pendown()
    fillcolor("white")
    begin_fill()
    wzor(b/2)
    end_fill()
    penup()
    setposition(o)
    pendown()

def g26(b):
    fillcolor("coral")
    begin_fill()
    wzor(b)
    end_fill()

def g37(b):
    q=position()
    fillcolor("coral")
    begin_fill()
    wzor(b)
    end_fill()
    penup()
    lt(30)
    fd(b)
    rt(120)
    fd(b/2)
    lt(90)
    pendown()
    fillcolor("white")
    begin_fill()
    wzor(b/2)
    end_fill()
    penup()
    setposition(q)
    pendown()

def rzad(b,n):
    napis=(str(n))
    for j in range(3):
        p=position()
        for i in range(len(str(n))-j):
            if int(napis[i])==0 or int(napis[i])==4 or int(napis[i])==8:
                g048(b)
            elif int(napis[i])==1 or int(napis[i])==5 or int(napis[i])==9:
                g159(b)
            elif int(napis[i])==2 or int(napis[i])==6:
                g26(b)
            elif int(napis[i])==3 or int(napis[i])==7:
                g37(b)
            penup()
            rt(90)
            fd(b*3)
            lt(90)
            pendown()
        penup()
        setposition(p)
        rt(150)
        fd(b)
        lt(60)
        fd(b)
        rt(60)
        fd(b)
        rt(60)
        fd(b)
        lt(120)
        fd(b)
        rt(60)
        fd(b)
        lt(150)
        pendown()

def gwiazdy(n):
    speed(0)
    b=560/(len(str(n))*3)
    h=sqrt(b**2-(b/2)**2)
    penup()
    bk(560/2-1.5*b)
    lt(90)
    fd(2*h)
    pendown()
    rzad(b,n)
    hideturtle()


tracer(0,0)
##gwiazdy(2490)
gwiazdy()
update()






























