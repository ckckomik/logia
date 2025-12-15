from math import *
from turtle import *

def kw(b,jaki,n,czy_dzielimy):
    if jaki == "czer":
        fillcolor("tomato")
    else:             
        fillcolor("yellow")
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

    if czy_dzielimy == False:
        return
    if n < 1:
##        bk(b/2)
##        rt(90)
##        bk(b/2)
##        lt(90)
        return
    
    fd(b/2)
    rt(90)
    fd(b/2)
    lt(90)
    
##    exit()
    for i in range(2):
        if (n-1) % 2 == 0:
            kw(b/2,"zolt",n-1,True)
            rt(90)
            kw(b/2,"czer",n-1,False)
            rt(90)
        else:
            kw(b/2,"czer",n-1,True)
            rt(90)
            kw(b/2,"zolt",n-1,False)
            rt(90)





def kwadraty(n):
    speed(0)
    b = 600
    penup()
    bk(300)
    lt(90)
    bk(300)
    pendown()
    kw(b,"czer",0,False)
    if n == 0:
        return

##    fd(b)
##    rt(90)
##    fd(b)
##    lt(90)
    
    penup()
    rt(90)
    fd(b/2)
    lt(90)
    fd(b/2)
    pendown()
    
    for i in range(2):
        if n % 2 == 0:
            kw(b/2,"zolt",n-1,True)
            rt(90)
            kw(b/2,"czer",n-1,False)
            rt(90)
        else:
            kw(b/2,"czer",n-1,True)
            rt(90)
            kw(b/2,"zolt",n-1,False)
            rt(90)
        




##tracer(0,0)
kwadraty(2)
print("koniec")
##update()

















