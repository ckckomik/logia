from math import *

def przes(przyst,czy_p,n,lista):
    gdzie_jest=przyst
    ile_zost=n
    poprz_kropka=False
    while ile_zost>0:
        if czy_p==True:
            for i in range(przyst,len(lista)):
                if ile_zost==0:
                    break
                if lista[i]==".":
                    poprz_kropka=True
                    continue
                poprz_kropka=False
                gdzie_jest+=1
                if poprz_kropka==True:
                    poprz_kropka=False
                    ile_zost-=1
                
            if ile_zost>0:
                czy_p=False
        else:
            if gdzie_jest==0 and czy_p==False:
                czy_p=True
                continue
            for i in range(gdzie_jest,-1,-1):
                if ile_zost==0:
                    break
                
                if lista[i]==".":
                    ile_zost+=1
                    continue
                
                gdzie_jest-=1
                ile_zost-=1
                
            if ile_zost>0:
                czy_p=True
            
    return(gdzie_jest,czy_p)

def tram(m,n):
    lista=[]
    czy_p=True
    for i in range(m):
        lista.append(chr(i+65))
        
    gdzie_wylodowal=-1
    for i in range(m):
        gdzie_wylodowal,czy_p=przes(gdzie_wylodowal,czy_p,n,lista)
        print(gdzie_wylodowal,czy_p,lista[gdzie_wylodowal])
        lista[gdzie_wylodowal]="."
##        if czy_p==True:
##        gdzie_wylodowal-=1
##        else:
##            gdzie_wylodowal+=1
    


tram(6,5)



































