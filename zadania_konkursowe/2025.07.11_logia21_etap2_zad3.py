from math import *

def samogloska(litera):
    if litera in ["a","e","i","o","u","y"]:
        return(True)
    else:
        return(False)

def waga_polozenie(slowo):
    waga=0
    for i in range(len(slowo)//2):
        waga+=(i+1)*2
    if len(slowo)%2==1:
        waga+=len(slowo)//2+1
    return waga


def waga_zdania():
    zdanie=input().split()
##    zdanie=["ala", "ma", "kota"]
    lista_wag_slow=[]
    waga_slowa=0
    
    for i in range(len(zdanie)):
        waga2=0
        slowo=zdanie[i]
        waga2+=waga_polozenie(slowo)
        
        for j in range(len(zdanie[i])):
            if samogloska(slowo[j]):
                waga2-=1
            else:
                waga2+=1

        
        lista_wag_slow.append([waga2,slowo])
    print(lista_wag_slow) 
    posortowane=sorted(lista_wag_slow)
    print(posortowane)
    for a in range(len(zdanie)):
        print(posortowane[a][1],end=' ')
    
waga_zdania()























