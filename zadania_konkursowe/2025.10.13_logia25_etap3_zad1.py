from math import *
from turtle import *

def kw(b,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def rekurencja(n,b):
    if n % 2 == 0:
        col = "tomato"
    else:
        col = "gold"
    kw(b,col)
    penup()
    fd(b/2)
    rt(90)
    fd(b/2)
    lt(90)
    pendown()
    if n == 0:
        penup()
        bk(b/2)
        rt(90)
        bk(b/2)
        lt(90)
        pendown()
        return
    rekurencja(n - 1,b/2)
    rt(180)
    rekurencja(n - 1,b/2)
    rt(90)
    if n % 2 == 0:
        col = "tomato"
    else:
        col = "gold"
    kw(b/2,col)
    rt(180)
    kw(b/2,col)
    lt(90)
    bk(b/2)
    rt(90)
    bk(b/2)
    lt(90)
    
def kwadraty(n):
    speed(0)
    b = 600
    penup()
    bk(300)
    lt(90)
    bk(300)
    pendown()

    rekurencja(n,b)
    hideturtle()


tracer(0,0)
##kwadraty(0)
##kwadraty(1)
##kwadraty(2)
##kwadraty(3)
##kwadraty(4)
kwadraty(7)
update()







































