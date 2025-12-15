from math import *
from turtle import *

def kw(a,ktory):
    if ktory==1:
        fillcolor("gold")
    else:
        fillcolor("green")
    begin_fill()
    for i in range(4):
        fd(a)
        rt(90)
    end_fill()

def rzad(a,ile,ktory):
    p=position()
    for i in range(ile):
        kw(a,ktory)
        fd(a)
    penup()
    setposition(p)
    pendown()

def wie(opis):
    speed(0)
    lista=[0]*52
    idx=0
    for i in range(1,len(opis)):
        if opis[i]==opis[i-1]:
            lista[idx]+=1
            if i==1:
                lista[idx]+=1
        else:
            idx+=1
            lista[idx]+=1

    for j in range(51,0,-1):
        if lista[j]==0:
            lista.pop(j)
        else:
            break
    a=400/(len(lista))
    penup()
    lt(180)
    fd(len(lista)*a/2)
    rt(90)
    bk(max(lista)*a/2)
    pendown()

    if opis[0]=="Y":
        ktory=1
    else:
        ktory=2
    
    z=position()
    for i in lista:
        print(lista)
        rzad(a,i,ktory)
        if ktory==1:
            ktory=2
        else:
            ktory=1
        penup()
        rt(90)
        fd(a)
        lt(90)
        pendown()
    penup()
    setposition(z)
    pendown()
    hideturtle()

tracer(0,0)
##wie('YYYYGGYGGGYYGGGYYYYYY')
##wie('YYGGGGGGGYGGYGGG')
wie('GGGYGGGYYYYYYYYGGGGGGYGGYGYYGGGGGGYGGGYYGGGGGGGGGYYG')
update() 
            


































