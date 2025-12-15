from math import *
from turtle import *

def kw(b):
    fillcolor("darkred")
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def pr(b1,b2):
    fillcolor("peachpuff3")
    begin_fill()
    for i in range(2):
        fd(b1)
        rt(90)
        fd(b2)
        rt(90)
    end_fill()

def pierwszy(b,jaki):
    p = position()
    if jaki == 1:
        pr(b*2,b)
        fd(b*2)
    else:
        pr(b,b)
        fd(b)
    kw(b)
    penup()
    setposition(p)
    pendown()
        
def kolejny(b,jaki):
    s = position()
    pierwszy(b,jaki)
    if jaki == 1:
        fd(b*3)
    else:
        fd(b*2)
    fillcolor("peachpuff3")
    begin_fill()
    lt(30)
    fd(b)
    lt(60)
    fd(b)
    lt(60)
    fd(b)
    rt(60)
    fd(b)
    rt(90)
    penup()
    fd(b*2)
    pendown()
    rt(90)
    fd(b*4)
    rt(90)
    fd(b*2)
    rt(90)
    fd(b)
    rt(90)
    end_fill()
    penup()
    setposition(s)
    pendown()

def rzad(b,ile,jaki):
    z = position()
    pierwszy(b,jaki)
    for i in range(ile):
        penup()
        rt(90)
        fd(b*3)
        lt(90)
        pendown()
        kolejny(b,jaki)
    penup()
    setposition(z)
    pendown()

def akwedukt(n):
    speed(0)
    b = 500/(1 + 3*(n-1))
    mb = 500/ (1+ 2* 3*(n-1))
    penup()
    bk(250)
    lt(90)
    bk(b*4.5 + mb*2)
    pendown()
    
    rzad(b,int(n - 1),1)
    fd(b*5)
    rzad(b,int(n - 1),2)
    fd(b*4)
    rzad(mb,int(n - 1)*2,3)
    fd(mb*4)
##    home()
    hideturtle()

tracer(0,0)
akwedukt(20)
update()

































