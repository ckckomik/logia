from turtle import *

def kw(b):
    for i in range(4):
        fd(b)
        rt(90)

def rysuj(b,czerwone,liczba_kolumn,kolumny):
    for i in range(liczba_kolumn):
        p = position()
        if i in czerwone:
            for j in range(len(kolumny[i])):
                if kolumny[i][j] == "1":
                    fillcolor("red")
                else:
                    fillcolor("white")
                begin_fill()
                kw(b)
                end_fill()
                fd(b)

        else:
            for j in range(len(kolumny[i])):
                if kolumny[i][j] == "0":
                    fillcolor("white")
                else:
                    fillcolor("gray")
                begin_fill()
                kw(b)
                end_fill()
                fd(b)
        penup()
        setposition(p)
        pendown()
        rt(90)
        fd(b)
        lt(90)

def WZOREK(h,s):
    speed(0)
    zurich = position()
    liczba_kolumn = len(s) // h
    kolumny = []
    czerwone = []
    najw = 1
    b = 400 / h
    penup()
    bk(liczba_kolumn * b / 2)
    lt(90)
    bk(200)
    pendown()

    for i in range(0,liczba_kolumn * h,h):
        kolumny.append(s[i : i + h])

    for i in range(liczba_kolumn):
        zlicz = kolumny[i].count("1")
        if zlicz > najw:
            najw = zlicz
            czerwone = [i]
        elif zlicz == najw:
            czerwone.append(i)

    rysuj(b,czerwone,liczba_kolumn,kolumny)

##    home()
    hideturtle()   


tracer(0,0)
##WZOREK(2,"10111001011011")
##WZOREK (3,"101010111010101010111")
WZOREK (5 ,"10001011101000101010")
update()















    
