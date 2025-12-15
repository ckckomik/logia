
def tablica_liczb():
    n = int(input())
    lista = list(map(int,input().split()))
    czynniki = []
    statusy = [0] * (n)

    for i in range(n):
        for j in range(n):
            if lista[j] == lista[i]:
                continue
            if lista[i] % lista[j] != 0:
                statusy[i] += 1

    print(*statusy)
    

tablica_liczb()






























