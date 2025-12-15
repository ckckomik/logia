from turtle import *
from math import *

def kw(dl):
    for i in range(4):
        fd(dl)
        rt(90)

def kwadraty(n, ile = 600):
    if ile == 600:
        bk(300)
        lt(90)
        bk(300)
        
    if n % 2 == 0:
        fillcolor("tomato")
        begin_fill()
        kw(ile)
        end_fill()
    else:
        fillcolor("gold")
        begin_fill()
        kw(ile)
        end_fill()

    if n > 0:
        fd(ile / 2)
        rt(90)
        fd(ile / 2)
        lt(90)
        kwadraty(n - 1, ile / 2)
        rt(180)
        kwadraty(n - 1, ile / 2)
        fd(ile / 2)
        rt(90)
        fd(ile / 2)
        lt(90)
        rt(180)
        
##    hideturtle()

shape("turtle")
tracer(0,0)
speed(0)
kwadraty(10)
update()










































