from turtle import *
from math import *

def pr(b,jaki,col):
    fillcolor(col)
    begin_fill()
    if jaki == "dol":
        fd(b)
        rt(90)
        fd(b)
        rt(90)
        fd(b*2)
        rt(90)
        fd(b)
        rt(90)
        fd(b)
    else:
        for i in range(2):
            fd(b*2)
            rt(90)
            fd(b)
            rt(90)
    end_fill()


def RYSUJ(s):
    speed(0)
    dl = len(s)
    b = 700 / dl
    penup()
    bk(700/2)
    lt(90)
    bk(b/2)
    pendown()

    for i in range(dl):
        if s[i] in "1234567890":
            pr(b,"gora","green")
            
        elif s[i] in "bdfhklt":
            pr(b,"gora","yellow")
            
        elif s[i] in "gjpqy":
            if s[i] in "aeiouy":
                color = "red"
            else:
                color = "yellow"
            pr(b,"dol",color)
        else:
            if s[i] in "aeiouy":
                color = "red"
            else:
                color = "yellow"
            fillcolor(color)
            begin_fill()
            for i in range(4):
                fd(b)
                rt(90)
            end_fill()
        penup()
        rt(90)
        fd(b)
        lt(90)
        pendown()

    hideturtle()



tracer(0,0)
##RYSUJ("2krokodyle")
##RYSUJ("kosmonautyka")
RYSUJ("bajka")
update()



























