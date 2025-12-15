from turtle import *

def tr(b):
    rt(30)
    fd(b)
    rt(120)
    fd(b)
    rt(120)
    fd(b)
    rt(90)

def zakolorowany(b):
    fillcolor("green")
    begin_fill()
    tr(b)
    end_fill()

def fragment(b,cyfra):
    if cyfra == 8 or cyfra == 9: 
        zakolorowany(b)
    else:
        tr(b)
        
    rt(30)
    fd(b)
    rt(60)
    fd(b)
    rt(90)
    
    if cyfra == 4 or cyfra == 5  or cyfra == 6  or cyfra == 7:
        zakolorowany(b)
    else:
        tr(b)

    rt(30)
    fd(b)
    rt(150)

    if cyfra == 2 or cyfra == 3 or cyfra == 6 or cyfra == 7: 
        zakolorowany(b)
    else:
        tr(b)
        
    rt(30)
    fd(b)
    rt(60)
    fd(b)
    rt(90)

    if cyfra == 1 or cyfra == 3  or cyfra == 5  or cyfra == 7 or cyfra == 9:
        zakolorowany(b)
    else:
        tr(b)

    rt(30)
    fd(b)
    rt(150)

def pasek(n):
    speed(0)
    b = 75
    penup()
    bk(b*len(str(n))+b/4)
    lt(90)
    pendown()
    
    for i in range(len(str(n))):
        fragment(b,int(str(n)[i]))

    home()
##    hideturtle()


tracer(0,0)
##pasek(4)
##pasek(95)
pasek(1203)
update()

































