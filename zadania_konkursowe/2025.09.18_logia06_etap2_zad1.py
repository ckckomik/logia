import random
from math import *
from turtle import *

def kw(b,zakolorowac):
    if zakolorowac:
        fillcolor("black")
        begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    if zakolorowac:
        end_fill()

def kolumna(b,ile):
    pozycje = []
    wylosowal = 0
    while wylosowal < ile:
        nowy = random.randint(0,3)
        if nowy not in pozycje:
            wylosowal += 1
            pozycje.append(nowy)
            
    pozycje = sorted(pozycje)
    for i in range(4):
        if i in pozycje:
            kw(b,True)
        else:
            kw(b,False)
        fd(b)
    bk(b*4)

def SIATKA(wzorzec):
    speed(0)
    if len(wzorzec) < 3:
        b = 750 / (len(wzorzec)*5)
    else:
        b = 750 / (len(wzorzec))
    penup()
    bk(375)
    lt(90)
    bk(250)

    for i in range(len(wzorzec)):
        print("m")
        kolumna(b,int(wzorzec[i]))
        rt(90)
        fd(b)
        lt(90)
    print(len(wzorzec))
    pendown()
    fd(b*4)
    lt(90)
    fd(b*len(wzorzec))
    lt(90)
    fd(b*4)
    lt(90)
    fd(b*len(wzorzec))
    lt(90)
    hideturtle()


tracer(0,0)
SIATKA("1121324112")
##SIATKA("1")
update()

































