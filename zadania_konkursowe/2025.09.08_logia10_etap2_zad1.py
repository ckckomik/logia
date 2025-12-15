from turtle import *
from math import *

def trap():
    fillcolor("red")
    begin_fill()
    end_fill()



def domki(n):
    speed(0)
    o_ile = 0.5 / (n - 1)
    dl = 1
    szer = 0
    pierwszy_bok = 450
    

    for i in range(n):
        szer += dl
        dl -= o_ile
        pierwszy_bok -= pierwszy_bok * o_ile
    print(dl)
    print(pierwszy_bok,o_ile)
    penup()
    bk(450 / dl)
    lt(90)
    bk(100) 
    pendown()
    
    






domki(3)
