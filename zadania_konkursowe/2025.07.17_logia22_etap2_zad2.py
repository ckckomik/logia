from math import *

def nasluch():
    ciagi = input().split()
    dl = len(ciagi[0])
    dll = len(ciagi[1])
    wow = 0
    ooo = 0
    if min(dl,dll) == dl:
        ciag1 = ciagi[0]
        ciag2 = ciagi[1]
    else:
        ciag1 = ciagi[1]
        ciag2 = ciagi[0]

    lista1 = [True] * min(dl,dll)
    lista2 = [True] * max(dl,dll)

    for i in range(len(ciag1)):
        #szukamy efektu wow
        if ciag1[i] == ciag2[i] and lista1[i] == True and lista2[i] == True:
            wow+=1
            lista1[i] = False
            lista2[i] = False
            
    if len(ciag1)!=1 and len(ciag2)!=1:
        for i in range(len(ciag1)):
            #szukamy efektu ooo
            for j in range(i+1,len(ciag2)):
                if ciag1[i] == ciag2[j] and lista1[i] == True and lista2[j]== True:
                    ooo+=1
                    lista1[i] = False
                    lista2[j] = False
                    
    print(int(wow*10+ooo))

nasluch()






































