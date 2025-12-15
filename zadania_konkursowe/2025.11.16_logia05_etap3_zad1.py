from turtle import *
from math import *

def r(b):
    lt(45)
    for i in range(4):
        fd(b)
        rt(90)
    rt(45)

def litera(b,c,jaka,czy):
    jedno = "adgjmpsvy"
    dwo = "behknqtwz"
    potro = "cfilorux"
    bk(c)
    if czy or czy == False:
        penup()
        bk(c)
        pendown()
    if jaka in jedno or jaka in dwo or jaka in potro:
        r(b)
    if jaka in dwo or jaka in potro:
        penup()
        bk(c/2)
        pendown()
        r(b)
        
    if jaka in potro:
        penup()
        bk(c/2)
        pendown()
        r(b)

def KIPU(słowa):
    slowa = słowa
    c = 600 / ((len(slowa) - 1) * 2)
    b = sqrt(c**2 / 2)
    pensize(1.5)
    penup()
    bk(300)
    lt(90)
    fd(420)
    pendown()

    for s in range(len(slowa)):
        slowo = slowa[s]
        p = position()
        licznik = 0
        for lit in slowo:
            if licznik == 0:
                litera(b,c,lit,True)
                licznik = 1
            else:
                litera(b,c,lit,False)
        penup()
        setposition(p)
        if s != len(slowa) -1:
            pendown()
        rt(90)
        fd(c*2)
        lt(90)
    hideturtle()        
        


tracer(0,0)
##KIPU(["a","b","c","abc"])
KIPU(["ala","ma","kota"])
update()


