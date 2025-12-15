
def gasienica():
    n = int(input())
    lista = list(map(int,input().split()))
    x = 0
    wynik = 0
    
    for x in range(0,n-2):
        z = x + 2
        for y in range(x+1, n-1):
            while z < n and lista[x] + lista[y] > lista[z]:
                z += 1
            wynik += z - y - 1

    return wynik


print(gasienica())






























