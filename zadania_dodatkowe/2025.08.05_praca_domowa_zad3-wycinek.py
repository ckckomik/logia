
def wycinek():
    n,s = list(map(int,input().split()))
    lista = list(map(int,input().split()))
    pocz = 0 
    max_dl = 0
    czy = "BRAK"
    
    for kon in range(n):
        suma = lista[kon]
        dl = 1
        while suma + lista[pocz] <= s and pocz < n:
            suma += lista[pocz]
            dl += 1
            if suma == s:
                max_dl = max(max_dl,n - dl)

    if max_dl > 0:
        czy = max_dl
        
    return czy   


print(wycinek())





























