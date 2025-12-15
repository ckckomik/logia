from turtle import *
from math import *

def kw(b,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b*2)
        rt(90)
    end_fill()

def pret(b1,b2):
    fillcolor("black")
    begin_fill()
    for i in range(2):
        fd(b1)
        rt(90)
        fd(b2)
        rt(90)
    end_fill()

def przes(b):
    penup()
    rt(90)
    fd(b*6)
    lt(90)
    pendown()

def rzad(b,ile):
    p = position()
    if ile == 0:
        przes(b)
        for i in range(5):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        for i in range(5):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)
            
    elif ile <= 5:
        for i in range(ile):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        przes(b)
        for i in range(5-ile):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        for i in range(5):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)
    else:
        for i in range(5):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        for i in range(ile - 5):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)
        przes(b)
        for i in range(10 - ile):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)
    penup()
    setposition(p)
    pendown()

def ustaw(n):
    speed(0)
    a = 10
    b = 25
    penup()
    bk(b*14)
    lt(90)
    bk(b*11)
    pendown()

    for i in range(2):
        pret(b*22,b)
        fd(b*22)
        rt(90)
        pret(b*28,b)
        fd(b*28)
        rt(90)
    fd(b)
    rt(90)
    fd(b)
    lt(90)
    s = position()
    for i in range(7):
        fd(b + a/2)
        rt(90)
        pret(b*26,a)
        lt(90)
        fd(b-a/2 + b)
    penup()
    setposition(s)
    pendown()

    for i in range(len(str(n))-1,-1,-1):
        rzad(b,int(str(n)[i]))
        fd(b*3)

    if len(str(n)) < 7:
        for i in range(7 - len(str(n))):
            rzad(b,0)
            fd(b*3)

    home()
##    hideturtle()    

##tracer(0,0)
##ustaw(123)
##update()

##tracer(0,0)
##ustaw(4056)
##update()

tracer(0,0)
ustaw(9000708)
update()




























