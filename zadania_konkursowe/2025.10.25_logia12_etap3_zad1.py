from math import *

def SUM(liczby):
    wyniki = []

    def rekurencja(liczby,suma):
        if len(liczby) == 0:
            wyniki.append(suma)
            return 
        rekurencja(liczby[1:len(liczby)],suma + liczby[0])
        rekurencja(liczby[1:len(liczby)],suma)

    rekurencja(liczby,0)
    for i in range(1001):
        if i not in wyniki:
            return i




print(SUM([1,2,3,4,100]))
print(SUM([1,1,2,3,5,18,21]))



























