from turtle import *
from math import *

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def rysowanie(b,ile):
    p = position()
    for i in range(ile):
        kw(b)
        b *= 1/3
        penup()
        fd(b)
        rt(90)
        fd(b)
        lt(90)
        pendown()
    penup()
    setposition(p)
    pendown()


def KWADRATY(lista):
    speed(0)
    pensize(1.5)
    penup()
    bk(700/2)
    lt(90)
    pendown()
    maxi = 0
    odl = (700 / len(lista)) * 1/5
    
    for i in lista:
        elem = str(i)
        print(elem)
        ile = elem.count('[')
        b = 700 / len(lista)
        rysowanie(b,ile)
        penup()
        rt(90)
        fd(700/len(lista))
        fd(odl)
        lt(90)
        pendown()
    hideturtle()



tracer(0,0)
##KWADRATY([[[]],[]])
KWADRATY([[],[[[]]],[[]]])
update()





