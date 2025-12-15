from turtle import *
from math import *

def nie(b):
    for i in range(4):
        fd(b)
        rt(90)

def tak(b):
    fillcolor("coral")
    begin_fill()
    nie(b)
    end_fill()

def rzedy(b,litera):
    p=position()
    h=heading()
    if ord(litera)-96>13:
        for i in range(13):
            nie(b)
            fd(b)
        bk(b*13)
        rt(90)
        fd(b)
        lt(90)
        for i in range(26,13,-1):
            if i+96==ord(litera):
                tak(b)
            nie(b)
            fd(b)
    else:
        for i in range(13):
            if i+97==ord(litera):
                tak(b)
            nie(b)
            fd(b)
        bk(b*13)
        rt(90)
        fd(b)
        lt(90)
        for i in range(13):
            nie(b)
            fd(b)
    penup()
    setposition(p)
    setheading(h)
    pendown()
        


def koduj(napis):
    speed(0)
    b=760/(len(napis)*2)
    penup()
    bk(760/2)
    lt(90)
    bk(b*13/2)
    pendown()

    for i in range(len(napis)):
        rzedy(b,napis[i])
##        break
        rt(90)
        if len(napis)%2==1:
            if i==len(napis)//2:
                fd(b)
            else:
                fd(b*2)
        else:
            fd(b*2)
        lt(90)
    hideturtle()

tracer(0,0)
koduj("znadnilukrokodyle")
##koduj("abcdmwxyz")
update()






















