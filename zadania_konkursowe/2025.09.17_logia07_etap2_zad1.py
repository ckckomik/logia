from math import *
from turtle import *

def tr(b):
    rt(30)
    fd(b)
    rt(120)
    fd(b)
    rt(120)
    fd(b)
    rt(90)

def zak(b):
    fillcolor("black")
    begin_fill()
    tr(b)
    end_fill()

def one(a,b):
    tr(a)
    zak(b)
    rt(30)
    fd(b)
    lt(30)
    tr(b)
    rt(60)
    tr(b)
    lt(30)
    bk(b)
    lt(30)

def four(a,b):
    h = heading()
    p = position()
    tr(a)
    tr(b)
    rt(30)
    fd(b)
    lt(30)
    tr(b)
    rt(90)
    fd(b)
    rt(30)
    zak(b)
    penup()
    setposition(p)
    setheading(h)
    pendown()

def two(a,b):
    tr(a)
    tr(b)
    rt(30)
    fd(b)
    lt(30)
    zak(b)
    rt(60)
    tr(b)
    lt(30)
    bk(b)
    lt(30)

def eight(a,b):
    tr(a)
    tr(b)
    rt(30)
    fd(b)
    lt(30)
    tr(b)
    rt(60)
    zak(b)
    lt(30)
    bk(b)
    lt(30)

def KODSUM(liczba):
    speed(0)
    liczby = [1,2,4,8]
    zbudowano = 0
    idx = 3
    ile = 0
    jaki = "dol"
    while zbudowano < liczba:
        if liczby[idx] > liczba - zbudowano:
            idx -= 1
        else:
            zbudowano += liczby[idx]
            if jaki == "dol":
                ile += 1
                jaki = "gora"
            else:
                jaki = "dol"
    a = 500 / ile
    b = a/2
    penup()
    bk(250)
    lt(90)
    rt(30) 
    fd(a)
    lt(30)
    pendown()
    narysowano = 0
    dolny = True
    idx = 3

    while narysowano < liczba:
        if liczby[idx] > liczba - narysowano:
            idx -= 1
            continue
        if dolny:
            penup()
            rt(30)
            bk(a)
            lt(30)
            pendown()
            dolny = False
        else:
            penup()
            rt(90)
            fd(a)
            lt(60)
            fd(a)
            rt(150)
            pendown()
            dolny = True
            
        if idx == 3:
            eight(a,b)
        elif idx == 2:
            four(a,b)
        elif idx == 1:
            two(a,b)
        else:
            one(a,b)
        if dolny: #bo gdy mamy gorny ustawiamy na dolny
            rt(180)
        narysowano += liczby[idx]
    
    hideturtle()


tracer(0,0)
##KODSUM(20)
KODSUM(51)
update()


















































    
