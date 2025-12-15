from turtle import *
from math import *

def lewa_strona(a,ile):
    p = position()
    lt(90)
    fd(300)
    rt(90)
    for i in range(ile):
        fd(a)
        rt(90)
        fd(a)
        lt(90)
    rt(45)
    fd(sqrt(2*(a**2)))
    lt(45)
    penup()
    setposition(p)
    pendown()

def prawa_strona(b,ile):
    p = position()
    rt(90)
    fd(300)
    lt(90)
    for i in range(ile):
        fd(b)
        lt(90)
        fd(b)
        rt(90)
    lt(45)
    fd(sqrt(2*(b**2)))
    rt(45)
    penup()
    setposition(p)
    pendown()

def tarasy(n):
    speed(0)
    pencolor("purple")
    penup()
    lt(90)
    bk(150)
    pendown()
    lewe_tarasy = 0
    prawe_tarasy = 0

    for i in range(len(str(n))):
        if int(str(n)[i]) %2 == 0:
            lewe_tarasy += 1
        else:
            prawe_tarasy += 1

    a = 300/(lewe_tarasy +1)
    b = 300/(prawe_tarasy +1)
    
    lewa_strona(a,lewe_tarasy)
    prawa_strona(b,prawe_tarasy)
    home()
##    hideturtle()
    

tracer(0,0)
##tarasy(14271)
##tarasy(124456789)
##tarasy(2648)
tarasy(12)
update()





























