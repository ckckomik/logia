
def szklanki():
    n = int(input())
    lista = list(map(int,input().split()))
    wynik = 0
    sr = sum(lista) / n
    
    for i in range(n):
        idx = 0
        zapotrzebowanie = sr - lista[i]
        czy = False
        while zapotrzebowanie > 0:
            zbedna_woda = lista[idx] - sr
            while zbedna_woda > 0 and zapotrzebowanie > 0:
                czy = True
                lista[idx] -= 1
                lista[i] += 1
                zapotrzebowanie -= 1
                zbedna_woda -= 1
                
            if czy:
                wynik += abs(idx - i)
            idx += 1
            
    print(wynik)


szklanki()




































