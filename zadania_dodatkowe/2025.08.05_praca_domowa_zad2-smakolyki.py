
def smakolyki(n,cukierki):
    wynik = 0
    wystapienia = set()
    pocz = 0
    
    for kon in range(n):
        while pocz < n and cukierki[pocz] not in wystapienia:
            wystapienia.add(cukierki[pocz])
            pocz += 1
            
        wynik += pocz - kon
        wystapienia.remove(cukierki[kon])

    return wynik


n = int(input())
cukierki = list(map(int,input().split()))
print(smakolyki(n,cukierki))

























