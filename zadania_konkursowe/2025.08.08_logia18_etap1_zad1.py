from turtle import *

def kw(ile,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(ile)
        rt(90)
    end_fill()

def rog(b):
    paris = position()
    ile = 9
    for j in range(2):
        kw(b * ile,"red")
        ile -= 2
        fd(b)
        rt(90)
        fd(b)
        lt(90)
        kw(b * ile,"white")
        fd(b)
        rt(90)
        fd(b)
        lt(90)
        ile -= 2
    kw(b,"red")
    setposition(paris)
    rt(90)
    fd(b * 7)
    lt(90)
    kw(b,"white")
    fd(b)
    rt(90)
    fd(b)
    lt(90)
    kw(b,"white")
    bk(b)
    rt(90)
    fd(b)
    lt(90)

def pr(b,ile):
    fillcolor("white")
    begin_fill()
    for i in range(2):
        fd(ile)
        rt(90)
        fd(b)
        rt(90)
    end_fill()
    fd(ile-b)

def fragment(b):
    fillcolor("red")
    begin_fill()
    fd(b*3)
    rt(90)
    fd(b*3)
    lt(90)
    fd(b)
    lt(90)
    fd(b*2)
    rt(90)
    fd(b*5)
    rt(90)
    fd(b*9)
    rt(90)
    fd(b*9)
    rt(90)
    fd(b*3)
    rt(90)
    fd(b*6)
    lt(90)
    fd(b*3)
    lt(90)
    fd(b)
    lt(90)
    fd(b*2)
    rt(90)
    fd(5*b)
    rt(90)
    fd(b*6)
    rt(90)
    end_fill()
    fd(b*2)
    rt(90)
    pr(b,b*5)
    lt(90)
    pr(b,b*2)
    fd(b)
    lt(90)
    fd(b*2)
    rt(90)
    fd(b)
    pr(b,b*3)
    fd(b)
    rt(90)
    pr(b,b*7)
    fd(b)
    rt(90)
    pr(b,b*7)
    lt(90)
    pr(b,b*3)
    bk(b)
    lt(90)
    bk(b*2)

def rzad(b):
    rog(b)
    for i in range(3):
        fragment(b)
    kw(b,"red")
    fd(b*2)
    kw(b,"red")
    bk(b*2)
    rt(90)
    fd(b)
    lt(90)
    fd(b*9)
    rt(90)
    
def rama():
    speed(0)
    b = 490/48
    penup()
    bk(490 / 2-9*b)
    lt(90)
    bk(490 / 2)
    lt(90)

    for i in range(4):
        rzad(b)

    pendown()
##    rt(90)
##    fd(490)
##    home()
    hideturtle()

tracer(0,0)
rama()
update()





























