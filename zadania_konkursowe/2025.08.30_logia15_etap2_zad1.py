from turtle import *
from math import *

def p(wys,szer,samogloska):
    if samogloska:
        for i in range(2):
            fd(wys)
            lt(90)
            fd(szer)
            lt(90)
        lt(90)
        fd(szer)
        rt(90)   
    else:
        for i in range(2):
            fd(wys)
            rt(90)
            fd(szer)
            rt(90)
        rt(90)
        fd(szer)
        lt(90)

def szyfr(alfabet,slowo):
    speed(0)
    penup()
    for i in range(10,len(slowo) * 10 + 1,10):
        bk(i / 2)
    lt(90)
    pendown()
    polnoc = heading()
    rt(180)
    poludnie = heading()
    lt(180)
    alfabet = list(alfabet)
    idx = 0

    for szer in range(10,len(slowo) * 10 + 1,10):
        wys = alfabet.index(slowo[idx]) + 1
        wys *= 10
        if slowo[idx] in ["a","e","i","o","u","y"]:
            setheading(poludnie)
            p(wys,szer,True)
        else:
            setheading(polnoc)
            p(wys,szer,False)
        idx += 1
    hideturtle()
        
tracer(0,0)
##szyfr("abcdefghijklmno","lajkonik")
##szyfr('abcde','abba')
##szyfr('acdeh','dach')
szyfr('rklot','otok')
update()































