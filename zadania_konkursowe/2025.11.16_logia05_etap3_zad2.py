from turtle import *
from math import *

def p(a,b):
    for i in range(2):
        fd(a)
        rt(90)
        fd(b)
        rt(90)

def PROS(lista,s,w):
    speed(0)
    temp = "".join(map(str,lista))
    spolgloski = 0
    for i in range(26):
        if chr(i + ord("a")) not in "aeiouy":
            spolgloski += temp.count(chr(i + ord("a")))
    samogloski = 0
    for slowo in lista:
        kandydat = 0
        kandydat += slowo.count("a")
        kandydat += slowo.count("e")
        kandydat += slowo.count("i")
        kandydat += slowo.count("o")
        kandydat += slowo.count("u")
        kandydat += slowo.count("y")
        samogloski = max(samogloski,kandydat)
    a = w / samogloski
    b = s / spolgloski
    pensize(1.5)
    penup()
    bk(s/2)
    lt(90)
    bk(w/2)
    pendown()

    for i in range(len(lista)):
        kandydat = 0
        slowo = lista[i]
        kandydat += slowo.count("a")
        kandydat += slowo.count("e")
        kandydat += slowo.count("i")
        kandydat += slowo.count("o")
        kandydat += slowo.count("u")
        kandydat += slowo.count("y")
        ileb = 0
        for j in range(26):
            if chr(j + ord("a")) not in "aeiouy":
                ileb += lista[i].count(chr(j+ ord("a")))
        p(a*kandydat,b*ileb)
        rt(90)
        fd(b*ileb)
        lt(90)
    hideturtle()



tracer(0,0)
##PROS(["ala","ma","kota"],222,111)
PROS(["abrakadabra","hokus","pokus"],360,111)
update()











