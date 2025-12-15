
def IleCyfr(liczba,podstawa):
    wynik = ""
    potega = 0
    while podstawa ** potega <= liczba: #= tez!
        potega += 1
    return potega
        

print(IleCyfr(123456,10))
print(IleCyfr(1,5))
print(IleCyfr(255,2))
print(IleCyfr(255,16))


















