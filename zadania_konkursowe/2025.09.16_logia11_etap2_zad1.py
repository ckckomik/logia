from math import *
from turtle import *

def gora(b):
    penup()
    fd(b)
    rt(90)
    pendown()
    fd(b*2)
    bk(b*2)
    lt(90)
    penup()
    bk(b)
    pendown()

def lewo(b):
    fd(b)
    bk(b)

def dol(b):
    rt(90)
    fd(b*2)
    bk(b*2)
    lt(90)

def prawo(b):
    penup()
    rt(90)
    fd(b*2)
    lt(90)
    pendown()
    fd(b)
    bk(b)
    penup()
    rt(90)
    bk(2*b)
    lt(90)
    pendown()

def kropka(b,k,ktore):
    penup()
    rt(90)
    if ktore == "prawe":
        fd(b*1.5)
    else:
        fd(b/2)
    lt(90)
    fd(b/3)
    fillcolor("black")
    begin_fill()
    rt(90)
    circle(k)
    lt(90)
    end_fill()
    bk(b/3)
    rt(90)
    if ktore == "prawe":
        bk(b*1.5)
    else:
        bk(b/2)
    lt(90)
    pendown()

def tr(b):
    a = sqrt((b**2)/2)
    rt(45)
    fd(a)
    rt(90)
    fd(a)
    rt(135)
    penup()
    fd(b)
    rt(90)
    pendown()

def lit(b,k,litera):
    if litera in "BDFHJLNPS":
        jakie = "prawe"
    else:
        jakie = "lewe"
    if litera not in "UWTYZ":
        kropka(b,k,jakie)
        if litera in "ABCDEFGHIJKL":
            dol(b)
        if litera in "ABCDGHIJMNOP":
            prawo(b)
        if litera in "CDEFIJKLOPRS":
            lewo(b)
        if litera in "GHIJKLMNOPRS":
            gora(b)
    else:
        if litera == "Z":
            penup()
            rt(90)
            fd(b/2)
            pendown()
            circle(b/2)
            penup()
            bk(b/2)
            pendown()
            lt(90)
        else:
            p = position()
            h = heading()
            if litera == "W":
                tr(b * 2)
            elif litera == "Y":
                penup()
                fd(b)
                rt(90)
                pendown()
                tr(b)
                lt(90)
                penup()
                bk(b)
                pendown()
            elif litera == "T":
                penup()
                fd(b)
                rt(90)
                fd(b*2)
                rt(90)
                pendown()
                tr(b* 2)
                penup()
                setposition(p)
                setheading(h)
                pendown()
            elif litera == "U":
                penup()
                rt(90)
                fd(b * 2)
                lt(180)
                pendown()
                tr(b)
                penup()
                setposition(p)
                setheading(h)
                pendown()
                

def Czekoladka(wyraz):
    speed(0)
    pensize(3)
    dl = len(wyraz)
    liczbay = wyraz.count("Y")
    liczbau = wyraz.count("U")
    liczbaz = wyraz.count("Z")
    b = 700 / ((dl-1)/4 + (dl - liczbay - liczbau - liczbaz)*2 +
                             liczbay/2 + liczbau/2 + liczbaz)  
    k = b / 6 #promien kropki
    penup()
    bk(350)
    lt(90)
    bk(b/2)
    pendown()

    for i in range(dl):
        lit(b,k,wyraz[i])
        penup()
        rt(90)
        if wyraz[i] in "YU":
            fd(b/2 + b/4)
        else:
            if wyraz[i] == "Z":
                bk(b)
            fd(b*2 + b/4)
        lt(90)
        pendown()

##    penup()
##    rt(90)
##    bk(b/4)
##    pendown()
##    pencolor("red")
##    bk(700)
##    home()
    hideturtle()

tracer(0,0)
##Czekoladka("LOGO")
##Czekoladka("SZYBA")
Czekoladka("TRATWA")
update()































    
