from turtle import *
from math import *

def sz(b):
    fillcolor("black")
    begin_fill()
    lt(30)
    for i in range(6):
        fd(b)
        rt(60)
    rt(30)
    end_fill()

def rzad(b,liczba):
    p = position()
    for i in range(liczba):
        sz(b)
        rt(90)
        fd(b*3)
        lt(90)
    setposition(p)
    rt(30)
    fd(b*3)
    lt(30)

def MAXTR(x):
    speed(0)
    trojkatne = []
    liczba = 1
    o_ile = 2
    penup()
    bk(300)
    lt(90)
    bk(350)
    
    while liczba < 401:
        trojkatne.append(liczba)
        liczba += o_ile
        o_ile += 1
    maxi = 1
    idx = 1
    while idx < len(trojkatne) and trojkatne[idx] <= x:
        maxi = trojkatne[idx]
        idx += 1
    n = maxi // 3 + maxi%3 # reszta max = 1 :)
    b = 720 / (idx*3) 
    for i in range(n + 1):
        rzad(b,idx)
        idx -= 1
    hideturtle()


tracer(0,0)
##MAXTR(45)
##MAXTR(8)
##MAXTR(400)
MAXTR(1)
update()









