from turtle import *
from math import *

def kw(dl):
    for i in range(4):
        fd(dl)
        rt(90)

def kol(b,czy):
    for i in range(len(czy)):
        if czy[i]:
            fillcolor("lime")
            begin_fill()
            kw(b)
            end_fill()
        else:
            kw(b)
        fd(b)
    fd(b)
    rt(90)

def abcdef(b,ile,licznik):
    for i in range(ile):
        fillcolor("lime")
        begin_fill()
        kw(b)
        fd(b)
        end_fill()
        licznik += 1
    return licznik

def ghij(b,ile,licznik):
    licznik = abcdef(b,5,licznik)
    rt(90)
    fd(b)
    for i in range(ile - licznik):
        fillcolor("lime")
        begin_fill()
        kw(b)
        end_fill()
        fd(b)
        licznik += 1
    return licznik

def klmn(b,ile,licznik):
##    licznik = abcdef(b,5,licznik)
##    exit()
    licznik = ghij(b,5,licznik)
##    exit()
    rt(90)
    fd(b)
    for i in range(ile - licznik):
        fillcolor("lime")
        begin_fill()
        kw(b)
        end_fill()
        fd(b)
        licznik += 1
    return licznik
    
    




def litera(b,literka):
    h = heading()
    w = position()
    ile = ord(literka) - 97
    licznik = 0

    if literka in "abcdef":
        licznik = abcdef(b,ile,licznik)
        
    elif literka in "ghij":
        licznik = ghij(b,ile,licznik)

    elif literka in "klmn":
        licznik = klmn(b,ile,licznik)
##            
##
##    elif literka in "opq":
##
##
##        
##    elif literka in "rst":
##
##
##    elif literka in "uv":
##
##
##
##
##    else:



##    penup()
##    setposition(w)
##    setheading(h)
##    pendown()
##    for i in range(5):
##        p = position()
##        for i in range(5):
##            kw(b)
##            rt(90)
##            fd(b)
##            lt(90)
##        penup()
##        setposition(p)
##        pendown()
##        fd(b)

   
    


    
        
            

def szyfruj(slowo,wys):
    speed(0)
    a = 760 / len(slowo)
    b = a / 5
    penup()
    lt(90)
    pendown()

    litera(b,"m")








##tracer(0,0)
szyfruj("programowanie",3)
##update()



##    ile = 4
##    licznik = 0
##    zostalo = ord(literka) - 97
##    
##    while licznik < 26:
##        for a in range(ile):
##            for i in range(ile):
##                if zostalo > 0:
##                    fillcolor("green")
##                    begin_fill()
##                    kw(b)
##                    end_fill()
##                else:
##                    kw(b)
##                fd(b)
##                licznik += 1
##                zostalo -= 1
##            fd(b)
##            rt(90)
##        ile -= 1
##        lt(90)
##        bk(b)
##        rt(90)











