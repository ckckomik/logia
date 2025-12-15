from math import *
from turtle import *

def zawijas(dl,liczba):
    p = position()
    h = heading()
    for i in range(liczba):
        fd(dl)
        lt(90)
        dl -= 4
    penup()
    setposition(p)
    setheading(h)
    pendown()

def koduj(napis):
    speed(0)
    b = 780/(len(napis) + (len(napis)-1) * 0.2)
    penup()
    bk(390)
    pendown()
    start = position()

    for i in napis:
        if i == "a":
            liczba = 1
        elif i == "b" or i == "f":
            liczba = 2
        elif i == "c" or i == "g" or i == "l":
            liczba = 3
        elif i == "d" or i == "h" or i == "m" or i == "q":
            liczba = 4
        elif i == "e" or i == "i" or i == "j" or i == "n" or i == "r" or i == "v":
            liczba = 5
        elif i == "k" or i == "o" or i == "s" or i == "w":
            liczba = 6
        elif i == "p" or i == "t" or i == "x":
            liczba = 7
        elif i == "u" or i == "y":
            liczba = 8
        else:
            liczba = 9

        zawijas(b,liczba)
        penup()
        fd(b + b/5)
        pendown()
    penup()
    setposition(start)
    pendown()
##    fd(780)
    hideturtle()


tracer(0,0)
koduj("matuszyk")
update()
















































