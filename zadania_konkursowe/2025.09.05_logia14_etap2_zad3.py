from math import *

def kosp(droga1,droga2):
    koszty = []
    litera = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cyfra = "1234567890"
    dotychczasowe = []

    for i in range(len(droga1)):
        if droga1[i] in litera:
            dotychczasowe.append(droga1[i])
            for j in range(len(droga2)):
                if droga2[j] in dotychczasowe:
                    dzielnica = droga2[j]
                    idx = 0
                    koszt = 0
                    while idx < len(droga1):
                        if droga1[idx] == dzielnica:
                            break
                        if droga1[idx] in cyfra:
                            koszt += int(droga1[idx])
                        idx += 1
                    idx = 0
                    while idx < len(droga2):
                        if droga2[idx] == dzielnica:
                            break
                        if droga2[idx] in cyfra:
                            koszt += int(droga2[idx])
                        idx += 1
                    koszty.append(koszt)

    if koszty == []:
        do_centrum = 0
        for i in droga1:
            if i in cyfra:
                do_centrum += int(i)
        for i in droga2:
            if i in cyfra:
                do_centrum += int(i)
        print(do_centrum)
    else:
        print(min(koszty))
        


kosp("D3E5J8","H3I2E4J6")
kosp("A3T5U6","B4G1Y4")	

kosp("A1","D3")	#moje
kosp("A1","A2")	
kosp("M1O2N3I4K5A6","C1H2O3M4I5K6")	







