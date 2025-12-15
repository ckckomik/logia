from math import *
from turtle import *

def czw(col,b1,b2):
    fillcolor(col)
    begin_fill()
    for i in range(2):
        fd(b1)
        rt(90)
        fd(b2)
        rt(90)
    end_fill()

def rysowanie(miedzy,b,ktore,kod):
    p = position()
    rt(90)
    bk(b)
    lt(90)
    if ktore == 0: #parter
        drzwi_zam = ["g","j","p","q"]
        drzwi_otw = ["y"]
        okna_otw = ["a","e","o","i","u"]
        for i in kod[0]:
            rt(90)
            fd(miedzy+b)
            lt(90)
            if i in drzwi_zam:
                czw("brown",2*b,b)
            elif i in drzwi_otw:
                czw("yellow",2*b,b)
            elif i in okna_otw:
                fd(b)
                czw("yellow",b,b)
                bk(b)
            else:
                fd(b)
                czw("brown",b,b)
                bk(b)
            
    elif ktore < len(kod)-1: #pietro
        for i in kod[ktore]:
            rt(90)
            fd(miedzy+b)
            lt(90)
            if i in ["a","e","o","i","u","y"]:
                fd(b)
                czw("yellow",b,b)
                bk(b)
            else:
                fd(b)
                czw("brown",b,b)
                bk(b)
                
    else: # dach
        for i in kod[-1]:
            rt(90)
            fd(b+miedzy)
            lt(90)
            if i in "bdfhklt":
                czw("black",2*b,b)
            else:
                czw("black",b,b)
    setposition(p)

def DOM(a,h,kod):
    speed(0)
    szer = a
    wys = h
    penup()
    bk(szer/2)
    lt(90)
    bk(wys/2)
    czw("light gray",wys,szer)
    for i in range(len(kod)):
        n = len(kod[i])
        miedzy = szer / (n**2 + n + 1)
        b = miedzy * n
        if b > (wys/(len(kod)-1))/3:
            b = (wys/(len(kod)-1))/3
        miedzy = (szer - n*b) / (n+1)
        rysowanie(miedzy,b,i,kod)
        fd(wys/(len(kod)-1))
    hideturtle()

tracer(0,0)
DOM(400,400,["jan","lubi","lot"])
##DOM(400,400,["janek","lubiii","lot"])
update()



























