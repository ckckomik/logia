
def warunek(lista):
    for i in range(1,len(lista)):
        if lista[i - 1] != lista[i] and lista.count(i) > 1:
            return False
    return True

def bracia():
    n = int(input())
    lista = list(map(int,input().split()))
    wynik = len(set(lista))
##    najw = max(lista)

    if n < 3:
        return wynik
    
    while warunek(lista) == False:
        najw = max(lista)
        najw_wyst = 0
        for i in range(1,najw):
            if najw_wyst < lista.count(i):
                najw_wyst = lista.count(i)
                ktora = i`
               
        while ktora in lista:
            lista.remove(ktora)
        
    wynik = len(set(lista))    
    print(wynik)


bracia()































