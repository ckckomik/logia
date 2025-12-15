from turtle import *
from math import *

def nie(b):
    for i in range(4):
        fd(b)
        rt(90)

def tak(b):
    fillcolor("black")
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def kod(napis):
    speed(0)
    lt(90)
    liczba=0
    lista=['']*27
    pencolor("gray")
    nnapis=list(napis)
    skipnast=False
    for i in range(len(napis)):
        if ord(nnapis[i])>=ord('0') and ord(nnapis[i])<=ord('9'):
            if skipnast==True:
                skipnast=False
                
                continue
            if ord(nnapis[i+1])>=ord('0') and ord(nnapis[i+1])<=ord('9'):
                liczba=int(napis[i])*10+int(napis[i+1])
                skipnast=True
            else:
                liczba=nnapis[i]
                skipnast=False
        else:
            lista[int(liczba)]+=(nnapis[i])
            
    for i in range(26,0,-1):
        if lista[i]=='':
            lista.pop(i)
        else:
            break

    b=468/(len(lista))
    penup()
    
    fd((int(len(lista))/2-1/2)*b-b)
    pendown()
    naj=ord("A")
    
    for i in range(len(napis)):
        if ord(napis[i])>naj:
            naj=ord(napis[i])

    penup()
    lt(90)
    fd((naj-64)/2*b)
    rt(90)
    pendown()

    print(naj)
    for j in range(ord("A"),naj+1):
        pocz=position()
        for i in range(1,len(lista)):
            if chr(j) in lista[i]:
                tak(b)
            else:
                nie(b)
                
            penup()
            bk(b)
            pendown()
        penup()
        setposition(pocz)
        rt(90)
        fd(b)
        lt(90)
        pendown()
    home()

    
    
    
tracer(0,0)
kod("1BCDEFG2AH3BDEG4CF5DE6DEG7BCDEFG8BDE9DE10CF11CF12BCEF")
update()

















