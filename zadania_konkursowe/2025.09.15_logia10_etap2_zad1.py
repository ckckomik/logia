from math import *
from turtle import *

def pr(dl1,dl2):
    for i in range(2):
        fd(dl1)
        rt(90)
        fd(dl2)
        rt(90)

def domek(b):
    fillcolor("lime")
    begin_fill()
    pr(b * 12,b*12)
    end_fill()
    rt(90)
    fd(b * 4)
    lt(90)
    fillcolor("light blue")
    begin_fill()
    pr(b*6,b*4)
    end_fill()
    penup()
    fd(b*7)
    lt(90)
    fd(b*3)
    rt(90)
    pendown()
    fillcolor("yellow")
    begin_fill()
    pr(b*4,b*4)
    end_fill()
    rt(90)
    penup()
    fd(b*6)
    lt(90)
    pendown()
    fillcolor("yellow")
    begin_fill()
    pr(b*4,b*4)
    end_fill()
    penup()
    fd(b*5)
    lt(90)
    fd(b*7)
    rt(120)
    pendown()
    fillcolor("red")
    begin_fill()
    fd(b*6)
    rt(60)
    fd(b*6)
    rt(60)
    fd(b*6)
    rt(120)
    fd(b*12)
    rt(90)
    end_fill()
    bk(b*12)

def DOMKI(n):
    speed(0)
    szer = 450
    ile = 0.5 / (n - 1)
    calkowita_szer = n - (n - 1) * ile
    print(calkowita_szer,ile)
    print()
    procent = 1
    a = procent/calkowita_szer * szer
    penup()
    bk(450/2)
    lt(90)
    bk(a/2) 
    pendown()
    
    for i in range(n):
        a = procent/calkowita_szer * szer
        b = a/12
        domek(b)
        rt(90)
        fd(a)
        lt(90)
        procent -= procent * ile
        print(a)
        
##    home()
    rt(90)
    bk(szer)
##    hideturtle()


tracer(0,0)
DOMKI(3)
##DOMKI(4)
##DOMKI(20)
update()












