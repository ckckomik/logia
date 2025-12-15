
def dzielniki(a,b):
    licznik = [1 for i in range(10_000_003)] #1=pierwsza
    wynik = 0

    for i in range(2,b // 2 + 10):
        if licznik[i] == 1:
            for j in range(i * 2,b//2+10,i):
                licznik[j] = 2
    if a == 1:
        a += 1
    for i in range(2,b+1):
        if licznik[i] == 1 and i ** 2 <= b and i ** 2 >= a:
            wynik += 1
        
    print(wynik)
            


##dzielniki(2,6)
##dzielniki(80_000,90_000)
dzielniki(1,10_000_000)
print("koniec")































