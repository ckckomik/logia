from turtle import *
from math import *

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def kw1(b):
    fillcolor("plum")
    begin_fill()
    kw(b)
    end_fill()

def kw2(b):
    fillcolor("lightskyblue")
    begin_fill()
    kw(b)
    end_fill()

def kolumna(litera,b):
    litery = [["x","x","x","x","x"],["x","x","x","x","y"],["x","x","x","x","y"],["x","x","x","y","y"],["x","x","y","x","x"],["x","x","y","x","y"],
              ["x","x","y","y","x"],["x","x","y","y","y"],["x","y","x","x","x"],["x","y","x","x","x"],["x","y","x","x","y"],["x","y","x","y","x"],
              ["x","y","x","y","y"],["x","y","y","x","x"],["x","y","y","x","y"],["x","y","y","y","x"],["x","y","y","y","y"],["y","x","x","x","x"],
              ["y","x","x","x","y"],["y","x","x","y","x"],["y","x","x","y","y"],["y","x","x","y","y"],["y","x","y","x","x"],["y","x","y","x","y"],
              ["y","x","y","y","x"],["y","x","y","y","y"]]

    litera = litery[ord(litera) - 65]
    
    for i in range(5):
        if litera[i] == "x":
            kw1(b)
        else:
            kw2(b)
        fd(b)
    bk(b * 5)
    rt(90)
    fd(b)
    lt(90)

def szyfruj(slowo):
    b = 400 / 5
    penup()
    bk(len(slowo) / 2 * b)
    lt(90)
    bk(400 / 2)
    pendown()

    for i in range(len(slowo)):
        kolumna(slowo[i],b)
##    home()
    hideturtle()


tracer(0,0)
szyfruj("GODZINAKODOWANIA")
update()




