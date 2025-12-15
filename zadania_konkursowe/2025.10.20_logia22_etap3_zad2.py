from math import *

def liczby_f():
    lista = [1,2]
    a = 1
    b = 2
    for i in range(8000):
        s = a + b
        lista.append(s)
        a = b
        b = s
    return lista

def fibonacciego():
    n = 16
    idx = 0
    fibonacci = liczby_f()

    def rekurencja(suma,idx,poprzedni):
        if suma + 1 * fibonacci[idx] > n:
            return False
        if poprzedni != 1 and suma + 1 * fibonacci[idx] == n:
            return "1"
        poprz0 = rekurencja(suma,idx + 1,0)
        poprz1 = rekurencja(suma + fibonacci[idx],idx + 1,1)
        
        if poprzedni != 1 and type(poprz1) == str:
             return poprz1 + "1"
        if type(poprz0) == str:
             return poprz0 + "0"
        return False
    
    print(rekurencja(0,0,0))


fibonacciego()







































