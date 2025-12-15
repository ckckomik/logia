from math import *
from turtle import *

def kodowanie(n):
    kod = ""
    while n > 0:
        reszta = n % 3
        kod = str(reszta) + kod
        n //= 3
    return kod

def krzyzyk(jaki,c,b):
    pensize(7)
    if jaki == "0":
        pencolor("light gray")
    elif jaki == "1":
        pencolor("red")
    else:
        pencolor("black")
    lt(45)
    fd(b*2)
    bk(b)
    rt(90)
    fd(b)
    bk(b*2)
    fd(b)
    lt(90)
    bk(b)
    rt(45)

def rzad(kod,c,n,b):
    p = position()
    idx = len(kod) - 1
    for i in range(n):
        if idx < 0:
            krzyzyk("0",c,b)
        else:
            krzyzyk(kod[idx],c,b)
        idx -= 1
        lt(90)
        penup()
        fd(c)
        rt(90)
        pendown()
    penup()
    setposition(p)
    pendown()

def HAFT(ll):
    speed(0)
    wiersze = []
    n = len(ll)
    c = 780 / n
    b = sqrt(c**2 / 2)
    penup()
    fd(780 / 2)
    lt(90)
    bk(780 / 2)
    pendown()
    ll = ll[::-1]
    for l in range(len(ll)):
        liczba = ll[l]
        kod = kodowanie(liczba)
        print(kod)
        rzad(kod,c,n,b)
        penup()
        fd(c)
        pendown()
    hideturtle()


tracer(0,0)
##HAFT([0,1,2,3,4,5,6,7,8])
##HAFT([26,16,3])
HAFT([1512,18168,50288,49532,49208,18600,16728,49640,50324,13128])
update()






































