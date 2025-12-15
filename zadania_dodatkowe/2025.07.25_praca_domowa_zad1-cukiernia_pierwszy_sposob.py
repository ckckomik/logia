def cukiernia(kolejka):
    wynik = 0
    idx = 0
    pocz = 0
    
    for i in range(len(kolejka)):
        najm = 9999999999999999999999999
        if pocz -1 == len(kolejka) -1:
            break
        for j in range(pocz,len(kolejka)):
            if kolejka[j] < najm:
                najm = kolejka[j]
                idx = j
                
        wynik += (najm * (idx - pocz + 1))
        pocz = idx + 1
    return wynik

n = int(input())   
kolejka = list(map(int,input().split()))
print(cukiernia(kolejka))
























