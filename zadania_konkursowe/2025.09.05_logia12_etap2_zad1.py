from turtle import *
from math import *

def x(b):
    p = position()
    h = heading()
    rt(45)
    fd(b * 2)
    bk(b)
    rt(90)
    bk(b)
    fd(b * 2)
    penup()
    setheading(h)
    setposition(p)
    pendown()

def kreska(c):
    fd(c)
    bk(c)

def pr(b,c):
    for i in range(2):
        fd(c)
        rt(90)
        fd(c / 2)
        rt(90)

def dwa(b,c):
    m = position()
    kreska(c)
    x(b)
    penup()
    rt(90)
    fd(c)
    lt(90)
    pendown()
    kreska(c)
    penup()
    setposition(m)
    pendown()

def trzy(b,c,poz):
    dwa(b,c)
    penup()
    rt(90)
    fd(c / 2)
    lt(90)
    pendown()
    kreska(c)
    penup()
    setposition(poz)
    pendown()

def szesc(b,c,c_pol,poz):
    trzy(b,c,poz)
    fd(c)
    rt(90)
    dwa(b,c)
    lt(90)
    bk(c)
    fd(c_pol)
    rt(90)
    kreska(c)
    lt(90)
    bk(c_pol)

def OL(s):
    speed(0)
    pensize(1.5)
    s = str(s)
    zlicz = s.count("9")
    c_pol = 720 / (len(s) * 2 - zlicz + len(s)-1)
    c = 2 * c_pol #!!
    b = sqrt((c ** 2) / 2)
    penup()
##    print(type(c),type(len(s)))
##    print((len(s) - zlicz)*c)
##    print((zlicz * c/2))
##    print((len(s)-1) * c/2)
##    bk(((zlicz * c/2) + (len(s) - zlicz)*c + (len(s)-1) * c/2) / 2)
    bk(360)
##    if zlicz > 0:
##        bk(zlicz * c/4)
    lt(90)
    bk(c / 2) #!!!!!!
    pendown()
    warsaw = position()

    for i in range(len(s)):
        if s[i] in "012345678":
            poz = position()
            if s[i] == "0":
                x(b)
            elif s[i] == "1":
                x(b)
                kreska(c)
            elif s[i] == "2":
                dwa(b,c)
            elif s[i] == "3":
                trzy(b,c,poz)
            elif s[i] == "4":
                trzy(b,c,poz)
                rt(90)
                kreska(c)
                lt(90)
            elif s[i] == "5":
                trzy(b,c,poz)
                fd(c)
                rt(90)
                dwa(b,c)
                lt(90)
                bk(c)
            elif s[i] == "6":
                szesc(b,c,c_pol,poz)
            elif s[i] == "7":
                szesc(b,c,c_pol,poz)
                rt(90)
                fd(c / 4)
                lt(90)
                pr(b,c)
                rt(90)
                bk(c / 4)
                lt(90)
            else:
                szesc(b,c,c_pol,poz)
                rt(90)
                fd(c / 4)
                lt(90)
                pr(b,c)
                rt(90)
                fd(c / 4)
                lt(90)
                pr(b,c)
                penup()
                setposition(poz)
                pendown()
            penup()
            rt(90)
            fd(c + c_pol)
            lt(90)
            pendown()
                
        else:
            pr(b,c)
            rt(90)
            penup()
            fd(c)
            lt(90)
            pendown()
##    penup()
##    setposition(warsaw)
##    pendown()
##    rt(90)
##    fd(720)
##    home()
    hideturtle()
    

tracer(0,0)
##OL(45432)
OL(1234567890)
##OL(9999999)
update()











    
