from math import *
from turtle import * 

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def oczko(a):
    x = sqrt(2 * (a**2))
    bk(x)
    lt(45)
    fillcolor("black")
    begin_fill()
    kw(a)
    rt(45)
    end_fill()
    fd(x)

def jedno(ca,a,b):
    p = position()
    kw(b)
    penup()
    fd(ca * 3.5)
    rt(90)
    fd(ca * 3)
    lt(90)
    pendown()
    oczko(a)
    penup()
    setposition(p)
    pendown()

def dwa(ca,a,b):
    z = position()
    kw(b)
    penup()
    fd(5.5 * ca)
    rt(90)
    fd(ca * 1)
    lt(90)
    pendown()
    oczko(a)
    penup()
    setposition(z)
    rt(90)
    fd(ca * 5)
    lt(90)
    fd(ca * 1.5)
    pendown()
    oczko(a)
    penup()
    setposition(z)
    pendown()

def trzy(ca,a,b):
    jedno(ca,a,b)
    dwa(ca,a,b)

def cztery(ca,a,b):
    dwa(ca,a,b)
    fd(b)
    rt(90)
    dwa(ca,a,b)
    lt(90)
    bk(b)

def piec(ca,a,b):
    cztery(ca,a,b)
    jedno(ca,a,b)
    
def szesc(ca,a,b):
    w = position()
    cztery(ca,a,b)
    penup()
    rt(90)
    fd(ca * 3)
    lt(90)
    fd(ca * 1.5)
    pendown()
    oczko(a)
    penup()
    fd(ca * 4)
    pendown()
    oczko(a)
    penup()
    setposition(w)
    pendown()

def karta(pierwsza,druga,ca,a,b):
    if pierwsza == "0":
        kw(b)
    elif pierwsza == "1":
        jedno(ca,a,b)
    elif pierwsza == "2":
        dwa(ca,a,b)
    elif pierwsza == "3":
        trzy(ca,a,b)
    elif pierwsza == "4":
        cztery(ca,a,b)
    elif pierwsza == "5":
        piec(ca,a,b)
    elif pierwsza == "6":
        szesc(ca,a,b)
    rt(90)
    fd(b)
    lt(90)
    if druga == "0":
        kw(b)
    elif druga == "1":
        jedno(ca,a,b)
    elif druga == "2":
        dwa(ca,a,b)
    elif druga == "3":
        trzy(ca,a,b)
    elif druga == "4":
        cztery(ca,a,b)
    elif druga == "5":
        piec(ca,a,b)
    elif druga == "6":
        szesc(ca,a,b)
    lt(90)
    fd(b)
    rt(90)
    
def DOMINO(gra):
    speed(0)
    penup()
    bk(350)
    lt(90)
    pendown()
    karty = []
    idx = 0

    while idx < len(gra) - 1:
        karty.append(gra[idx] + gra[idx + 1])
        idx += 1

    for k in range(len(karty)):
        sprawdzana = karty[k]
        for i in range(len(karty)):
            if i == k:
                continue
            if karty[i] == sprawdzana or karty[i][::-1] == sprawdzana:
                return "Błąd"
    b = 700 / len(karty) /2 
    ca = b / 6
    a = sqrt((ca ** 2)/2)
    for i in range(len(karty)):
        karta(karty[i][0],karty[i][1],ca,a,b)
        rt(90)
        fd(b * 2)
        lt(90)
    hideturtle()


tracer(0,0)
print(DOMINO("0123456"))
##print(DOMINO("232"))
update()














    































