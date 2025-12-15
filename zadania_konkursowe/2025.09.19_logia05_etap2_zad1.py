from turtle import *
from math import *

def slup(b,ile,jak):
    fd(ile*b)
    if jak == "gora":
        rt(90)
    else:
        lt(90)
    fd(b)
    if jak == "gora":
        rt(90)
    else:
        lt(90)
    fd(ile*b)
    lt(180)

def GRAFKOD(liczba):
    speed(0)
    stri = str(liczba)
    b = 700 / (len(stri)) / 3
    rt(90)
    dol = heading()
    lt(90)
    penup()
    bk(350)
    lt(90)
    gora = heading()
    pendown()

    for i in range(len(stri)):
        n = int(stri[i])
        if (i+1) % 2 == 0:
            setheading(gora)
            jak = "gora"
        else:
            setheading(dol)
            jak = "dol"
        slup(b,n,jak)
    hideturtle()
    
    

##GRAFKOD(4236)
##GRAFKOD(11001)
GRAFKOD(912345678909876543219)




