
def pionek():
    n = int(input())
    lista = list(map(int,input().split()))
    punkty = lista.copy()
    idx = 1

    while idx < n:
        podzbior = []
        dodal = False
        
        if idx >= 6:    
            for i in range(idx - 6, idx):
                podzbior.append(lista[i])
        else:
            for i in range(0, idx):
                podzbior.append(lista[i])
                
        for i in podzbior:
            if i > 0:
                punkty[idx] += i
                dodal = True
                
        if dodal == False:
            punkty[idx] += max(podzbior)
        idx += 1

    if n <= 6 and sum(lista) < 0:
        punkty[-1] = lista[-1]
    
    print(punkty[-1])
    
    
pionek()

##7
##-1 -2 -3 -3 -2 -1 100

































