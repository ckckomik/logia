from turtle import *
from math import *

def pr(dl1,dl2,col):
    fillcolor(col)
    begin_fill()
    for i in range(2):
        fd(dl1)
        rt(90)
        fd(dl2)
        rt(90)
    end_fill()

def trp(b):
    fillcolor("red")
    begin_fill()
    rt(30)
    fd(b)
    rt(60)
    fd(b)
    rt(60)
    fd(b)
    rt(120)
    fd(b*2)
    rt(90)
    end_fill()

def domek(a,b):
    p = position()
    pr(a,a,"lime")
    rt(90)
    fd(b*4)
    lt(90)
    pr(b*6,b*4,"cyan")
    penup()
    fd(b*7)
    lt(90)
    fd(b*3)
    rt(90)
    pendown()
    pr(b*4,b*4,"yellow")
    penup()
    rt(90)
    fd(b*6)
    lt(90)
    pendown()
    pr(b*4,b*4,"yellow")
    penup()
    setposition(p)
    pendown()
    fd(a)
    trp(b*6)
    bk(a)

def DOMKI(n):
    speed(0)
    penup()
    bk(225)
    lt(90)
    bk(300)
    pendown()
    if n == 1:
        domek(450,450/12)
        hideturtle()
        return
    a = 600 / n
    b = a / 12
    d = a / 2 / (n-1)

    for i in range(n):
        domek(a,b)
        rt(90)
        fd(a)
        lt(90)
        a -= d
        b = a / 12
    hideturtle()
    

tracer(0,0)
##DOMKI(1)
##DOMKI(3)
DOMKI(4)
update()


































