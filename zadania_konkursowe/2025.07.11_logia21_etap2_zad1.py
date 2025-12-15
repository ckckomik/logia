from turtle import *
from math import *

def rzad(ile,ktory):
    p=position()
    for j in range(ile):
        fillcolor("green")
        begin_fill()
        for i in range(4):
            fd(50)
            rt(90)
        end_fill()
        fd(50)
    if ktory==1:
        one()
    elif ktory==2:
        two()
    elif ktory==3:
        three()
    elif ktory==4:
        four()
    penup()
    setposition(p)
    pendown()
    rt(90)
    fd(50)
    lt(90)

def one():
    fillcolor("gray")
    begin_fill()
    rt(30)
    fd(50)
    rt(120)
    fd(50)
    rt(120)
    fd(50)
    rt(90)
    end_fill()

def two():
    fillcolor("gray")
    begin_fill()
    fd(50)
    rt(150)
    fd(50)
    lt(120)
    fd(50)
    rt(150)
    fd(50)
    rt(90)
    fd(50)
    rt(90)
    end_fill()

def three():
    rt(90)
    fd(50)
    lt(90)
    c=sqrt(2*(50**2))
    fillcolor("gray")
    begin_fill()
    fd(50)
    lt(135)
    fd(c)
    lt(135)
    fd(50)
    lt(90)
    end_fill()
    lt(90)
    fd(50)
    rt(90)

def four():
    fd(50)
    rt(90)
    three()
    lt(90)
    bk(50)

def schemat(lista):
    speed(0)
    penup()
    lt(180)
    fd(50*(len(lista))/2)
    rt(90)
    pendown()
    for i in range(len(lista)):
        print(i)
        if i!=len(lista)-1:
            if lista[i]>lista[i-1] and i+1<=len(lista) and lista[i]>lista[i+1]:
                rzad(lista[i],1)
            elif lista[i]<lista[i-1] and i+1<=len(lista) and lista[i]<lista[i+1]:
                rzad(lista[i],2)
            elif i+1<=len(lista) and lista[i+1]>lista[i]:
                rzad(lista[i],3)
            elif lista[i-1]>lista[i]:
                rzad(lista[i],4)
            else:
                rzad(lista[i],0)
        else:
            if lista[i]>lista[i-1] and lista[i]>lista[0]:
                rzad(lista[i],1)
                
            elif lista[i]<lista[i-1] and lista[i]<lista[0]:
                rzad(lista[i],2)
                
            elif lista[0]>lista[i]:
                rzad(lista[i],3)
                
            elif lista[i-1]>lista[i]:
                rzad(lista[i],4)
                
            else:
                rzad(lista[i],0)
    home()
##    hideturtle()
tracer(0,0)
schemat([5,4,4,3,3])
##schemat([2,4,5,3,2,4,2])
update()








