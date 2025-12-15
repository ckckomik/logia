from math import *

def minimalna_liczba(sciana,k):
    dl_sciany = len(sciana)
    prefiks = [0]*(dl_sciany+1)
    lista=list(sciana) #Tworzymy liste ze sciany
    najm = 9999999999999999

    # Zamiana W/B na 1/0
    for W_lub_B in range(dl_sciany):
        if lista[W_lub_B] == "W":
            lista[W_lub_B] = 1
        else:
            lista[W_lub_B] = 0
            
    # Tworzymy sumy prefiksowe
    for i in range(1,dl_sciany+1):
        prefiks[i] = prefiks[i-1] + lista[i-1]

    # Szukamy najmniejszej roznicy w sumach prefiksowych
    for i in range(1, dl_sciany-k+1):
        pocz = i
        kon = i+k
        roznica = prefiks[kon] - prefiks[pocz]
        if roznica < najm:
            najm = roznica
            
    #Specjalny przypadek gdy sciana zawiera "B" i k = 1 <- Brak zmian     
    if k==1 and "B" in sciana:
        najm = 0
    
    return najm

sciana = input()
k = int(input())
print(minimalna_liczba(sciana,k))
























