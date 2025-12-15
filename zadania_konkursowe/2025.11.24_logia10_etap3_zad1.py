import random
from turtle import * 

def kw(b,col):
    fillcolor(col)
    begin_fill()
    for i in range(4):
        fd(b)
        rt(90)
    end_fill()

def otaczajace_poz(zajete):
    lista = []
    idxy = []
    zajete = sorted(zajete)
    if zajete[0] % 10 != 0:
        lista.append(zajete[0] - 10 - 1)
        lista.append(zajete[0] - 1)
        lista.append(zajete[0] + 10 - 1)
    for i in range(len(zajete)):
        lista.append(zajete[i] + 10)
        lista.append(zajete[i] - 10)
    if len(zajete) > 1:
        if zajete[0] % 9 != 0:
            lista.append(zajete[-1] - 10 + 1)
            lista.append(zajete[-1] + 1)
        lista.append(zajete[-1] + 10 - 1) 
    for n in range(len(lista)):
        if lista[n] > 99 or lista[n] < 0:
            idxy.append(n)
    for idx in idxy[::-1]:
        lista.pop(idx)
    lista = set(lista)
    return lista

def otaczajace_pion(zajete):
    lista = []
    idxy = []
    zajete = sorted(zajete)
    if zajete[0] % 10 != 0:
        lista.append(zajete[0] - 10 - 1)
    lista.append(zajete[0] - 10)
    if zajete[0] % 9 != 0:
        lista.append(zajete[0] - 10 + 1)
    for i in range(len(zajete)):
        if zajete[-1] % 9 != 0:
            lista.append(zajete[i] + 1)
        if zajete[-1] % 10 != 0:
            lista.append(zajete[i] - 1)
    if len(zajete) > 1:
        if zajete[-1] % 9 != 0:
            lista.append(zajete[-1] + 10 + 1)
        lista.append(zajete[-1] + 10)
        if zajete[-1] % 10 != 0:
            lista.append(zajete[-1] + 10 - 1)
    for n in range(len(lista)):
        if lista[n] > 99 or lista[n] < 0:
            idxy.append(n)
    for idx in idxy[::-1]:
        lista.pop(idx)
    lista = set(lista)
    return lista




##def sprawdzanie(pola,los,dl):
    
    



def losowanie(pola,dl):
    nie_mozna = True
    while nie_mozna:
        nie_mozna = False
        los = random.randint(0,99)
        
        



def STATKI():
    speed(0)
    b = 40
    pensize(1.5)
    pola = ["w" for i in range(100)]
    penup()
    bk(200)
    lt(90)
    bk(200)
    pendown()

    for dl in range(4,0,-1):
        for i in range(abs(dl - 4)+1):
            losowanie(pola,dl)
        break

    print(otaczajace_pion([89,99]))

 



tracer(0,0)
STATKI()
update()













