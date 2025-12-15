from turtle import *
from math import *

def zwykly(b):
    for i in range(4):
        fd(b)
        rt(90)

def zamalowany(b):
    fillcolor("coral")
    begin_fill()
    zwykly(b)
    end_fill()

def litera(b,literka):
    p = position()
    poz = 0
    for i in range(13):
        if ord(literka)-97 == poz:
            zamalowany(b)
        else:
            zwykly(b)
        fd(b)
        poz += 1
    rt(90)
    fd(b)
    lt(90)
    bk(b)
    for j in range(13):
        if ord(literka)-97 == poz:
            zamalowany(b)
        else:
            zwykly(b)
        penup()
        bk(b)
        pendown()
        poz += 1

    penup()
    setposition(p)
    pendown()

def koduj(napis):
    speed(0)
    b = 30
    b = 760/(len(napis) * 2)
    penup()
    bk(380)
    lt(90)
    bk(b * 6.5)
    pendown()

    for i in range(len(napis)):
        litera(b,napis[i])
        rt(90)
        fd(b*2)
        lt(90)
        
    home()
    hideturtle()
    
##tracer(0,0)
##koduj("abcdmwxyz")
##update()

tracer(0,0)
koduj("znadnilukrokodyle")
update()

























