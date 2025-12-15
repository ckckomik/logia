from turtle import *
from math import *

def kw(b,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b*2)
        rt(90)
    end_fill()

def pret(dl1,dl2):
    fillcolor("black")
    begin_fill()
    for i in range(2):
        fd(dl1)
        rt(90)
        fd(dl2)
        rt(90)
    end_fill()

def przemieszczenie(b):
    penup()
    rt(90)
    fd(b*6)
    lt(90)
    pendown()

def rzad(b,ile_prawo):
    if ile_prawo == 0:
        przemieszczenie(b)
        for i in range(5):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        for i in range(5):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)
            
    elif ile_prawo <= 5:
        for i in range(ile_prawo): #czerwone po prawej
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
            
        przemieszczenie(b)
        
        for i in range(5 - ile_prawo):  #czerwone konczymy
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)
        for i in range(5):  #zolte
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)

    else:
        for i in range(5):
            kw(b,"red")
            rt(90)
            fd(b*2)
            lt(90)

        for i in range(ile_prawo - 5):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)

        przemieszczenie(b)

        for i in range(10 - ile_prawo):
            kw(b,"gold")
            rt(90)
            fd(b*2)
            lt(90)

def ustaw(n):
    speed(0)
    a = 10
    b = 25
    str_n = str(n)
    penup()
    bk(b* 14)
    lt(90)
    bk(b* 11)
    pendown()
    for i in range(2):
        pret(b,28*b)
        fd(b*22)
        rt(90)
        pret(b,b*22)
        fd(b*28)
        rt(90)
    fd(b)
    rt(90)
    fd(b)
    lt(90)

    # wszystkie prety rysuje tera
    q = position()
    for i in range(7):
        fd(25 - 10/2)
        pret(a, 26*b)
        fd(b*2 +10/2)
    penup()
    setposition(q)
    pendown()

    for i in range(len(str_n)-1,-1,-1):
        p=position()
        rzad(b,int(str_n[i]))
        penup()
        setposition(p)
        fd(b*3)
        pendown()

    if len(str_n) < 7:
        for i in range(7 -len(str_n)): 
            zurich = position()
            rzad(b,0)
            penup()
            setposition(zurich)
            fd(b*3)
            pendown()
    
    home()
##    hideturtle()

tracer(0,0)
##ustaw(123)
##ustaw(4056)
ustaw(9000708)
update()


































