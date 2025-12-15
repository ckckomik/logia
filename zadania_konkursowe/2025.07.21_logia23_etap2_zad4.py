from math import *

def pamiec_absolutna():
##    n = int(input())
##    lista = list(map(int,input().split()))
    n = 5
    lista = [1,5,3,4,5,2,3,4,2,1]
##    n = 3
##    lista = [1 ,1 ,2 ,2, 3, 3]
    
##    n = 6
##    lista = [6 ,6 ,5 ,4, 3, 5, 2, 4, 1, 3, 2, 1]
    wynik = 0
    ile_mamy = [0] * (n+1)
    ktora_w_parze = 1
    idx = n*2 
    for i in range(n*2-1,-1,-1):
        idx -= 1
        print(lista[i],i)
        if ile_mamy[lista[i]] != 0: #druga karta do pary
            if ktora_w_parze == 2:     # 2ga czesc pary
                idx 
##                print(lista[i])
                wynik += 0.5
            else:         #1sza czesc pary
                wynik += 0.5
##            
##            ile_mamy[lista[i]] = 1
    
        else: #pierwsza do pary
            ile_mamy[lista[i]] = 1
            wynik += 0.5
            
    print(wynik)
##        if ile_mamy[numer] == 0:
##            ile_mamy[numer] = 1
##            
##        elif ile_mamy[numer] == 1:
##            ile_mamy[numer] = 2
##            wynik += 1
##        
##        cz_ruchu = 2
##        numer = lista[i-1]
##
##        if ile_mamy[numer] == 0:
##            ile_mamy[numer] = 1
##
##        elif ile_mamy[numer] == 1:
##            wynik += 2
##            ile_mamy[numer] = 2

    
        


pamiec_absolutna()
        
















































