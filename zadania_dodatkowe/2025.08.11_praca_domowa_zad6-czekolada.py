from math import *

########################################################
def znajdz(x,y,liczba_x,liczba_y):
    max_x = [0,-1]  # wart,idx
    max_y = [0,-1]
    
    for i in range(len(x)):
        if x[i][2] == False and x[i][1] > max_x[0]:
            max_x[0] = x[i][1]
            max_x[1] = i 

    for i in range(len(y)):
        if y[i][2] == False and y[i][1] > max_y[0]:
            max_y[0] = y[i][1]
            max_y[1] = i 
    zlicz_x = 0
    zlicz_y = 0
    if max_x[0] == max_y[0]:
        for i in x:
            if i[2] == False:
                zlicz_x += 1

        for i in y:
            if i[2] == False:
                zlicz_y += 1
                
        if zlicz_x > zlicz_y:
            return "y",max_y[1]
        else:
            return "x",max_x[1]

    if max_x[0] > max_y[0]:
        return "x",max_x[1]
    else:
        return "y",max_y[1]

########################################################

def tnij(x,y,co,idx):
    if co == "x":
        wynik = x[idx][0]
    else:
        wynik = y[idx][0]

    if co == "x":
        x[idx][2] = True
        for i in range(len(y)):
            y[i][1] += y[i][0]
            if y[i][2] == True:
                wynik += x[idx][0]
    else:
        y[idx][2] = True
        for i in range(len(x)):
            x[i][1] += x[i][0]
            if x[i][2] == True:
                wynik += y[idx][0]

    return wynik

########################################################

def czekolada():
##    liczba_x,liczba_y = list(map(int,input().split()))]
    x = []
    y = []
    liczba_x,liczba_y = 6 , 4
    wejscie_x = [2,1,3,1,4]
    wejscie_y = [4,2,1]
    wynik = 0
    
    for i in range(liczba_x - 1):
        x.append([wejscie_x[i],wejscie_x[i],False])

    for i in range(liczba_y - 1):
        y.append([wejscie_y[i],wejscie_y[i],False])
    
    while True:
        co,idx = znajdz(x,y,liczba_x,liczba_y)
        if idx == -1:
            break
        
        wynik += tnij(x,y,co,idx)

    return wynik

########################################################

print(czekolada())






























