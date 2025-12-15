import random

def quicksort1(lista,pocz = 0,kon = -1):
    if pocz == kon:
        return 
    if kon == -1:
        kon = len(lista)-1
        
    x = lista[kon]
    i = pocz - 1
    for j in range(pocz,kon):
        if lista[j] < x:
            i += 1
            lista[i],lista[j] = lista[j],lista[i]
            
    lista[i+1],lista[kon] = lista[kon],lista[i+1]
    quicksort1(lista, pocz, i)
    quicksort1(lista, i+1, kon)


##lista = list(map(int,input().split()))
####lista = [5,2,1,6,3,7,4,11,13,-5,25,100)
##lista = []
##for i in range(20):
##    lista.append(random.randint(-1000,1000))
##quicksort1(lista)
##print(lista)


def quicksort_pana(lista, pocz = 0, kon = -1):
    if kon == -1:
        kon = len(lista)-1


    if pocz >= kon:
        return
       
    x = lista[kon]
    i = pocz
    for j in range(pocz, kon):
        if lista[j] < x:
            lista[i],lista[j] = lista[j],lista[i]
            i += 1
           
    lista[i],lista[kon] = lista[kon],lista[i]
    quicksort_pana(lista, pocz, i-1)
    quicksort_pana(lista, i+1, kon)




lista = []
##lista = list(map(int,input().split()))
for i in range(600):
    lista.append(random.randint(-1000,1000))
quicksort_pana(lista)
print(lista)





















