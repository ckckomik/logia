from math import *

def naszyjniki():
    wejscie = str(7719668571)
    red = [1,7]
    blue = [2,4,9] 
    green = [3,6,8] 
    white = [5]
    lista = []
    
    for i in range(len(wejscie)):
        if int(wejscie[i]) in red:
            lista.append([int(wejscie[i]),"red"])
        elif int(wejscie[i]) in blue:
            lista.append([int(wejscie[i]),"blue"])
        elif int(wejscie[i]) in green:
            lista.append([int(wejscie[i]),"green"])
        else:
            lista.append([int(wejscie[i]),"white"])

##    print(lista)
    zwiekszyl = False

    for i in range(len(wejscie) // 2):
        if int(wejscie[i]) != int(wejscie[- 1 - i]):
            if lista[i][0] > lista[i][1]:
                if lista[i][0] in red:
                    lista






    print(lista)
             








naszyjniki()



##if lewy_kolor != prawy_kolor:
##            idx = 0
##            if lewy_kolor == "red" and prawa_cyfra < max(red):
##                pocz_prawa_cyfra = prawa_cyfra
##                while lista[- 1 - i][0] < pocz_prawa_cyfra:
##                    lista[- 1 - i][0] = red[idx]
##                    idx += 1
##                lista[- 1 - i][1] = lewy_kolor
##                
##            elif prawy_kolor == "red" and prawa_cyfra > max(red):
##                pocz_lewa_cyfra = lewa_cyfra
##                while lista[i][0] < pocz_lewa_cyfra:
##                    lista[i][0] = red[idx]
##                    idx += 1
##                lista[i][1] = prawy_kolor
##                
##            elif lewy_kolor == "blue" and prawa_cyfra < max(blue):
##                pocz_prawa_cyfra = prawa_cyfra
##                while lista[- 1 - i][0] <= pocz_prawa_cyfra:
##                    lista[- 1 - i][0] = blue[idx]
##                    idx += 1
##                lista[- 1 - i][1] = lewy_kolor
##                
##            elif prawy_kolor == "blue" and prawa_cyfra > max(blue):
##                pocz_lewa_cyfra = lewa_cyfra
##                while lista[i][0] < pocz_lewa_cyfra:
##                    lista[i][0] = blue[idx]
##                    idx += 1
##                lista[i][1] = prawy_kolor
##
##            elif lewy_kolor == "green" and prawa_cyfra < max(green):
##                pocz_prawa_cyfra = prawa_cyfra
##                while lista[- 1 - i][0] <= pocz_prawa_cyfra:
##                    lista[- 1 - i][0] = green[idx]
##                    idx += 1
##                lista[- 1 - i][1] = lewy_kolor
##                
##            elif lewy_kolor == "green" and prawa_cyfra > max(green):
##                pocz_lewa_cyfra = lewa_cyfra
##                while lista[i][0] < pocz_lewa_cyfra:
##                    lista[i][0] = green[idx]
##                    idx += 1
##                lista[i][1] = prawy_kolor
##
##            elif lewy_kolor == "white" and prawa_cyfra < max(white):
##                lista[- 1 - i][0] = 5
##                lista[- 1 - i][1] = lewy_kolor
##
##            elif lewy_kolor == "white" and prawa_cyfra > max(white):
##                lista[i][0] = 5
##                lista[- 1 - i][1] = lewy_kolor
##
##            zwiekszyl = True
##
##        war = False
##        liczba = ""
##        gdzie = 0
##        ile = 1
##        for j in range(len(wejscie)):
##            if lista[j][0] > int(wejscie[j]) and war == False:
##                war = True
##                gdzie = ile
##            liczba += str(lista[j][0])
##            ile *= 10
##        
##        if zwiekszyl:
##            print(liczba,gdzie,prawa_cyfra,lewa_cyfra)
##            if prawy_kolor == "red" and gdzie != 0  and int(liczba) - (lista[- 1 - i][0] - min(red)) * gdzie > int(wejscie):
##                print("wszedl",lewa_cyfra,prawa_cyfra)
##                lista[- 1 - i][0] = min(red)
##            elif prawy_kolor == "blue" and gdzie != 0  and int(liczba) - (lista[- 1 - i][0] - min(blue)) * gdzie > int(wejscie):
##                print("wszedl",lewa_cyfra,prawa_cyfra)
##                lista[- 1 - i][0] = min(blue)
##            elif prawy_kolor == "green" and gdzie != 0  and int(liczba) - (lista[- 1 - i][0] - min(green)) * gdzie > int(wejscie):
##                print("wszedl",lewa_cyfra,prawa_cyfra)
##                lista[- 1 - i][0] = min(green)
##
##    print(lista)



























